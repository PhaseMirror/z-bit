import numpy as np

class TunnelingDriver:
    """
    Implements off-diagonal tunneling drivers for Fock space exploration.
    Used to accelerate transitions between search states.
    """
    def __init__(self, dimension: int):
        self.dimension = dimension

    def get_nearest_neighbor_tunneling(self, strength: float = 0.05) -> np.ndarray:
        """
        Returns a tridiagonal Hamiltonian term: H_tunnel = strength * sum(|i><i+1| + h.c.)
        """
        H = np.zeros((self.dimension, self.dimension), dtype=complex)
        for i in range(self.dimension - 1):
            H[i, i+1] = strength
            H[i+1, i] = strength
        return H

    def get_prime_coupled_tunneling(self, primes: list, strength: float = 0.05) -> np.ndarray:
        """
        Couples states that share a prime factor.
        Research-level driver for semantic dynamics.
        """
        # Simplification: couple index i to i+p for each p in primes
        H = np.zeros((self.dimension, self.dimension), dtype=complex)
        for p in primes:
            for i in range(self.dimension - p):
                H[i, i+p] = strength
                H[i+p, i] = strength
        return H
