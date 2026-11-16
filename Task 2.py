import os
from cryptography.hazmat.primitives import hashes, hmac
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.backends import default_backend

#=============================================================================
#HMAC: Client/Server Message Authentication = Symmetric Key 1 Shared Key 1 Padlock
#=============================================================================
def hmac_client_server_exchange():
    print("HMAC Authentication (Client/Server)")
    #Shared secret key known only to the Client and Server
    shared_key = os.urandom(32)
    original_message = b"Craig Lewis ST20317192: Send 500 Aria"

    #CLIENT: Generate HMAC for the message
    h = hmac.HMAC(shared_key, hashes.SHA256(), backend=default_backend())
    h.update(original_message)
    mac_tag = h.finalize()
    print(f"Client sent message: {original_message}")

    #ATTACKER: Intercepts and tampers with the message in transit
    tampered_message = b"Craig Lewis ST20317192: Send 5000 Aria"
    print(f"Attacker altered message to: {tampered_message}")

    #SERVER: Attempts to verify the MAC against the tampered message
    try:
        h_server = hmac.HMAC(shared_key, hashes.SHA256(), backend=default_backend())
        h_server.update(tampered_message)
        h_server.verify(mac_tag)
        print("Server accepted the message.")
    except InvalidSignature:
        print("Server rejected the message: HMAC verification failed (Tampering Detected)!\n")


#=====================================================================================================
#RSA: Document Signing and Verification = Asymmetric Paired Keys: 2 Keys: 1. Private and 1 Public key.
#=====================================================================================================
def rsa_digital_signature():
    print("RSA Digital Signature Verification")
    #Generate Asymmetric Keypair (Private for signing, Public for verifying)
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048, backend=default_backend())
    public_key = private_key.public_key()

    document = b"CONFIDENTIAL: Project Passkey Architecture v1.0"

    #SENDER: Sign the document using the private key
    signature = private_key.sign(
        document,
        padding.PKCS1v15(),
        hashes.SHA256()
    )
    print(f"Sender signed document: {document}")

    #ATTACKER: Alters the document payload
    tampered_document = b"CONFIDENTIAL: Project Passkey Architecture v2.0"
    print(f"Attacker altered document to: {tampered_document}")

    #RECEIVER: Attempts to verify the signature using the public key
    try:
        public_key.verify(
            signature,
            tampered_document,
            padding.PKCS1v15(),
            hashes.SHA256()
        )
        print("Receiver verified the signature successfully.")
    except InvalidSignature:
        print("Receiver rejected the document: RSA Signature verification failed (Tampering Detected)!\n")


if __name__ == "__main__":
    hmac_client_server_exchange()
    rsa_digital_signature()