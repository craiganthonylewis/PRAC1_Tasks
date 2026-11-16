#This shows quantum keys are too big, compared to classical keys which are tiny. both have advantages and disadvantages shown in results..
import time
from kyber_py.ml_kem import ML_KEM_512
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization


def post_quantum_ml_kem():
    """Simulates Post-Quantum Key Encapsulation using pure Python ML-KEM."""

    start_time = time.perf_counter()

    # [CLIENT]: Generates keypair (encapsulation key, decapsulation key)
    ek, dk = ML_KEM_512.keygen()

    # [SERVER]: Encapsulates the shared secret using Client's public key
    shared_secret_server, ciphertext = ML_KEM_512.encaps(ek)

    # [CLIENT]: Decapsulates the ciphertext to retrieve the shared secret
    shared_secret_client = ML_KEM_512.decaps(dk, ciphertext)

    end_time = time.perf_counter()

    # Verify the key exchange was successful
    assert shared_secret_client == shared_secret_server

    # Measure sizes and time (wrapped in bytes() to ensure accurate length counting)
    pk_size = len(bytes(ek))
    ct_size = len(bytes(ciphertext))
    exec_time = (end_time - start_time) * 1000  # Convert to milliseconds

    return pk_size, ct_size, exec_time


def classical_ecdh():
    """Simulates a Classical Key Exchange using Elliptic Curve (SECP256R1)."""
    start_time = time.perf_counter()

    # [CLIENT]: Generates keypair
    client_private_key = ec.generate_private_key(ec.SECP256R1())
    client_public_key = client_private_key.public_key().public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    # [SERVER]: Generates keypair
    server_private_key = ec.generate_private_key(ec.SECP256R1())
    server_public_key = server_private_key.public_key().public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    end_time = time.perf_counter()

    pk_size = len(client_public_key)
    ct_size = len(server_public_key)
    exec_time = (end_time - start_time) * 1000  # Convert to milliseconds

    return pk_size, ct_size, exec_time


if __name__ == "__main__":
    print("--- POST-QUANTUM VS CLASSICAL KEY EXCHANGE METRICS ---")

    try:
        pq_pk, pq_ct, pq_time = post_quantum_ml_kem()
        print("\n[Post-Quantum: ML-KEM-512 (Pure Python)]")
        print(f"Public Key Size:  {pq_pk} bytes")
        print(f"Ciphertext Size:  {pq_ct} bytes")
        print(f"Execution Time:   {pq_time:.4f} ms")
        print("Status:           Encapsulation/Decapsulation Successful!")

        c_pk, c_ct, c_time = classical_ecdh()
        print("\n[Classical: ECDH SECP256R1]")
        print(f"Public Key Size:  {c_pk} bytes")
        print(f"Payload Size:     {c_ct} bytes")
        print(f"Execution Time:   {c_time:.4f} ms")

        print("\n--- COMPARISON ANALYSIS ---")
        print(f"PQ Public Key is {pq_pk / c_pk:.1f}x larger than Classical.")
        print(f"PQ Ciphertext is {pq_ct / c_ct:.1f}x larger than Classical.")

    except Exception as e:
        print(f"Error during execution: {e}")