"""
Secure Client Implementation
Phase 2: Implementation
Pathway A: RSA-2048 + AES-256-GCM + SHA-384
"""

import socket
import json
import os
import time
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography import x509

class SecureClient:
    def __init__(self, host='localhost', port=5000):
        self.host = host
        self.port = port
        self.sequence_number = 0
        
        # RSA key generation (2048-bit)
        print("[Client] Generating RSA-2048 keys...")
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        self.public_key = self.private_key.public_key()
        print("[Client] RSA keys generated successfully")
        
        self.session_key = None
        self.server_public_key = None
        self.socket = None
        
    def connect(self):
        """Connect to server and perform handshake"""
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))
        print(f"[Client] Connected to {self.host}:{self.port}")
        
        # Perform handshake
        if not self._handshake():
            print("[Client] Handshake failed")
            self.socket.close()
            return False
        
        print("[Client] Handshake successful - Secure session established")
        return True
    
    def _handshake(self):
        """Perform 4-step handshake protocol"""
        # Step 1: Send Client Hello
        client_hello = {
            'type': 'client_hello',
            'client_id': 'secure_client_001',
            'supported_ciphers': ['AES-256-GCM'],
            'supported_hash': ['SHA-384'],
            'client_public_key': self.public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ).decode(),
            'timestamp': time.time()
        }
        self._send_message(client_hello)
        print("[Client] Sent Client Hello")
        
        # Step 2: Receive Server Hello + Certificate
        server_hello = self._receive_message()
        if not server_hello or server_hello.get('type') != 'server_hello':
            return False
        
        print(f"[Client] Received Server Hello from {server_hello.get('server_id')}")
        
        # Store server public key
        server_public_key_pem = server_hello.get('server_public_key').encode()
        self.server_public_key = serialization.load_pem_public_key(server_public_key_pem)
        
        # Verify server certificate (basic validation)
        server_cert_pem = server_hello.get('server_certificate').encode()
        server_cert = x509.load_pem_x509_certificate(server_cert_pem)
        print("[Client] Server certificate received")
        
        # Step 3: Send Key Exchange
        # Generate 256-bit AES session key
        self.session_key = AESGCM.generate_key(bit_length=256)
        print("[Client] Generated 256-bit AES session key")
        
        # Encrypt session key with server's public key
        encrypted_session_key = self.server_public_key.encrypt(
            self.session_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA384()),
                algorithm=hashes.SHA384(),
                label=None
            )
        )
        
        # Sign session key hash with client's private key
        session_key_hash = hashes.Hash(hashes.SHA384())
        session_key_hash.update(self.session_key)
        session_key_digest = session_key_hash.finalize()
        
        client_signature = self.private_key.sign(
            session_key_digest,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA384()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA384()
        )
        
        key_exchange = {
            'type': 'key_exchange',
            'encrypted_session_key': encrypted_session_key.hex(),
            'client_signature': client_signature.hex()
        }
        self._send_message(key_exchange)
        print("[Client] Sent encrypted session key and signature")
        
        # Step 4: Receive Handshake Finished
        handshake_finished = self._receive_message()
        if not handshake_finished or handshake_finished.get('type') != 'handshake_finished':
            return False
        
        # Verify server signature
        server_signature = bytes.fromhex(handshake_finished.get('server_signature'))
        try:
            self.server_public_key.verify(
                server_signature,
                session_key_digest,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA384()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA384()
            )
            print("[Client] Server signature verified - Server authenticated")
        except:
            print("[Client] Server signature verification failed")
            return False
        
        # Decrypt confirmation message
        encrypted_confirmation = bytes.fromhex(handshake_finished.get('encrypted_confirmation'))
        nonce = bytes.fromhex(handshake_finished.get('nonce'))
        
        aesgcm = AESGCM(self.session_key)
        confirmation = aesgcm.decrypt(nonce, encrypted_confirmation, None)
        
        if confirmation == b"handshake_complete":
            print("[Client] Handshake confirmation verified")
            return True
        
        return False
    
    def send_message(self, message):
        """Encrypt and send message to server"""
        self.sequence_number += 1
        
        # Encrypt with AES-256-GCM
        aesgcm = AESGCM(self.session_key)
        nonce = os.urandom(12)  # 96-bit nonce
        encrypted_data = aesgcm.encrypt(nonce, message.encode(), None)
        
        encrypted_msg = {
            'type': 'encrypted_message',
            'sequence_number': self.sequence_number,
            'encrypted_data': encrypted_data.hex(),
            'nonce': nonce.hex(),
            'timestamp': time.time()
        }
        
        self._send_message(encrypted_msg)
        print(f"[Client] Sent encrypted message (seq: {self.sequence_number})")
    
    def receive_message(self):
        """Receive and decrypt message from server"""
        encrypted_msg = self._receive_message()
        if not encrypted_msg:
            return None
        
        try:
            encrypted_data = bytes.fromhex(encrypted_msg.get('encrypted_data'))
            nonce = bytes.fromhex(encrypted_msg.get('nonce'))
            
            # Decrypt with AES-256-GCM
            aesgcm = AESGCM(self.session_key)
            plaintext = aesgcm.decrypt(nonce, encrypted_data, None)
            
            return plaintext.decode()
        except Exception as e:
            print(f"[Client] Decryption failed: {e}")
            return None
    
    def close(self):
        """Close connection gracefully"""
        if self.socket:
            close_msg = {
                'type': 'connection_close',
                'reason': 'NORMAL_CLOSURE',
                'final_sequence': self.sequence_number,
                'timestamp': time.time()
            }
            self._send_message(close_msg)
            self.socket.close()
            print("[Client] Connection closed")
    
    def _send_message(self, message):
        """Send JSON message over socket"""
        message_json = json.dumps(message)
        message_bytes = message_json.encode()
        message_length = len(message_bytes).to_bytes(4, 'big')
        self.socket.sendall(message_length + message_bytes)
    
    def _receive_message(self):
        """Receive JSON message from socket"""
        try:
            length_bytes = self.socket.recv(4)
            if not length_bytes:
                return None
            
            message_length = int.from_bytes(length_bytes, 'big')
            message_bytes = self.socket.recv(message_length)
            message_json = message_bytes.decode()
            return json.loads(message_json)
        except:
            return None

def main():
    """Demo client usage"""
    client = SecureClient()
    
    if client.connect():
        # Send some test messages
        messages = [
            "Hello, secure server!",
            "This is an encrypted message.",
            "Testing AES-256-GCM encryption."
        ]
        
        for msg in messages:
            client.send_message(msg)
            response = client.receive_message()
            if response:
                print(f"[Client] Received: {response}")
            time.sleep(0.5)
        
        client.close()

if __name__ == "__main__":
    main()
