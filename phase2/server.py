"""
Secure Server Implementation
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
from cryptography.x509.oid import NameOID
import datetime

class SecureServer:
    def __init__(self, host='localhost', port=5000):
        self.host = host
        self.port = port
        self.sequence_number = 0
        
        # RSA key generation (2048-bit)
        print("[Server] Generating RSA-2048 keys...")
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        self.public_key = self.private_key.public_key()
        
        # Generate self-signed certificate
        self.certificate = self._generate_certificate()
        print("[Server] RSA keys and certificate generated successfully")
        
        self.session_key = None
        self.client_public_key = None
        
    def _generate_certificate(self):
        """Generate self-signed X.509 certificate"""
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, u"TR"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"SecureServer"),
            x509.NameAttribute(NameOID.COMMON_NAME, u"localhost"),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            self.public_key
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.datetime.now(datetime.UTC)
        ).not_valid_after(
            datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=365)
        ).sign(self.private_key, hashes.SHA384())
        
        return cert
    
    def start(self):
        """Start the secure server"""
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((self.host, self.port))
        server_socket.listen(1)
        
        print(f"[Server] Listening on {self.host}:{self.port}")
        
        while True:
            client_socket, address = server_socket.accept()
            print(f"[Server] Connection from {address}")
            
            try:
                self._handle_client(client_socket)
            except Exception as e:
                print(f"[Server] Error: {e}")
            finally:
                client_socket.close()
                self.sequence_number = 0
                self.session_key = None
                print("[Server] Connection closed")
    
    def _handle_client(self, client_socket):
        """Handle client connection with handshake and messaging"""
        # Handshake Phase
        if not self._handshake(client_socket):
            print("[Server] Handshake failed")
            return
        
        print("[Server] Handshake successful - Secure session established")
        
        # Messaging Phase
        self._messaging_loop(client_socket)
    
    def _handshake(self, client_socket):
        """Perform 4-step handshake protocol"""
        # Step 1: Receive Client Hello
        client_hello = self._receive_message(client_socket)
        if not client_hello or client_hello.get('type') != 'client_hello':
            return False
        
        print(f"[Server] Received Client Hello from {client_hello.get('client_id')}")
        
        # Store client public key
        client_public_key_pem = client_hello.get('client_public_key').encode()
        self.client_public_key = serialization.load_pem_public_key(client_public_key_pem)
        
        # Step 2: Send Server Hello + Certificate
        server_hello = {
            'type': 'server_hello',
            'server_id': 'secure_server_001',
            'selected_cipher': 'AES-256-GCM',
            'selected_hash': 'SHA-384',
            'server_public_key': self.public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ).decode(),
            'server_certificate': self.certificate.public_bytes(
                serialization.Encoding.PEM
            ).decode(),
            'timestamp': time.time()
        }
        self._send_message(client_socket, server_hello)
        print("[Server] Sent Server Hello + Certificate")
        
        # Step 3: Receive Key Exchange
        key_exchange = self._receive_message(client_socket)
        if not key_exchange or key_exchange.get('type') != 'key_exchange':
            return False
        
        # Decrypt session key with server private key
        encrypted_session_key = bytes.fromhex(key_exchange.get('encrypted_session_key'))
        self.session_key = self.private_key.decrypt(
            encrypted_session_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA384()),
                algorithm=hashes.SHA384(),
                label=None
            )
        )
        print("[Server] Session key received and decrypted")
        
        # Verify client signature
        client_signature = bytes.fromhex(key_exchange.get('client_signature'))
        session_key_hash = hashes.Hash(hashes.SHA384())
        session_key_hash.update(self.session_key)
        session_key_digest = session_key_hash.finalize()
        
        try:
            self.client_public_key.verify(
                client_signature,
                session_key_digest,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA384()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA384()
            )
            print("[Server] Client signature verified - Client authenticated")
        except:
            print("[Server] Client signature verification failed")
            return False
        
        # Step 4: Send Handshake Finished
        # Sign session key hash
        server_signature = self.private_key.sign(
            session_key_digest,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA384()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA384()
        )
        
        # Encrypt confirmation message
        aesgcm = AESGCM(self.session_key)
        nonce = os.urandom(12)
        encrypted_confirmation = aesgcm.encrypt(nonce, b"handshake_complete", None)
        
        handshake_finished = {
            'type': 'handshake_finished',
            'server_signature': server_signature.hex(),
            'encrypted_confirmation': encrypted_confirmation.hex(),
            'nonce': nonce.hex()
        }
        self._send_message(client_socket, handshake_finished)
        print("[Server] Sent Handshake Finished")
        
        return True
    
    def _messaging_loop(self, client_socket):
        """Handle encrypted messaging after handshake"""
        print("[Server] Ready to receive encrypted messages")
        
        while True:
            # Receive encrypted message
            encrypted_msg = self._receive_message(client_socket)
            if not encrypted_msg:
                break
            
            if encrypted_msg.get('type') == 'connection_close':
                print("[Server] Client requested connection close")
                break
            
            # Decrypt and verify message
            plaintext = self._decrypt_message(encrypted_msg)
            if plaintext:
                print(f"[Server] Received: {plaintext}")
                
                # Send encrypted response
                response = f"Server received: {plaintext}"
                self._send_encrypted_message(client_socket, response)
    
    def _decrypt_message(self, encrypted_msg):
        """Decrypt AES-GCM encrypted message"""
        try:
            sequence_number = encrypted_msg.get('sequence_number')
            encrypted_data = bytes.fromhex(encrypted_msg.get('encrypted_data'))
            nonce = bytes.fromhex(encrypted_msg.get('nonce'))
            
            # Decrypt with AES-256-GCM
            aesgcm = AESGCM(self.session_key)
            plaintext = aesgcm.decrypt(nonce, encrypted_data, None)
            
            return plaintext.decode()
        except Exception as e:
            print(f"[Server] Decryption failed: {e}")
            return None
    
    def _send_encrypted_message(self, client_socket, message):
        """Encrypt and send message using AES-256-GCM"""
        self.sequence_number += 1
        
        # Encrypt with AES-256-GCM
        aesgcm = AESGCM(self.session_key)
        nonce = os.urandom(12)
        encrypted_data = aesgcm.encrypt(nonce, message.encode(), None)
        
        encrypted_msg = {
            'type': 'encrypted_message',
            'sequence_number': self.sequence_number,
            'encrypted_data': encrypted_data.hex(),
            'nonce': nonce.hex(),
            'timestamp': time.time()
        }
        
        self._send_message(client_socket, encrypted_msg)
    
    def _send_message(self, client_socket, message):
        """Send JSON message over socket"""
        message_json = json.dumps(message)
        message_bytes = message_json.encode()
        message_length = len(message_bytes).to_bytes(4, 'big')
        client_socket.sendall(message_length + message_bytes)
    
    def _receive_message(self, client_socket):
        """Receive JSON message from socket"""
        try:
            length_bytes = client_socket.recv(4)
            if not length_bytes:
                return None
            
            message_length = int.from_bytes(length_bytes, 'big')
            message_bytes = client_socket.recv(message_length)
            message_json = message_bytes.decode()
            return json.loads(message_json)
        except:
            return None

if __name__ == "__main__":
    server = SecureServer()
    server.start()
