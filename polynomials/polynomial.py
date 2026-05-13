class Polynomial:
    """"
    A quick and simple class demonstrating python's data model.
    The polynomials will be represented as lists and the power based on the indices.
    An example:
    Polynomial([1,4,5]) = 1+4x+5x^2.
    Polynomial([0,4,3]) = 4x+3x^2.
    """
    def __init__(self,coeffs):
        if not isinstance(coeffs, list):
            raise TypeError("Coefficients must be provided in list format.")
        self.coeffs = coeffs
    
    def __repr__(self):
        """A friendly developer representation of the polynomial e.g: 2+5x+10x^2"""
        items = []
        for power, coeff in enumerate(self.coeffs):
            if coeff !=0:
                if power == 0:
                    items.append(str(coeff))
                elif power == 1:
                    items.append(f"{coeff}x")
                else:
                    items.append(f"{coeff}x^{power}")
        return "+".join(items) if items else "0"
    
    def __eq__(self, other):
        """Making an equality check based on coefficeints"""
        return self.coeffs == other.coeffs
            
    def __add__(self, other):
        """"Adding two polynomials"""
        max_len = max(len(self.coeffs), len(other.coeffs))
        new_coeffs = [0] * max_len
        for i in range(max_len):
            a = self.coeffs[i] if i < (len(self.coeffs)) else 0
            b = other.coeffs[i] if i < (len(other.coeffs)) else 0
            new_coeffs[i] = a + b
        return Polynomial(new_coeffs)

    def __mul__(self, other): 
        """"Multiplying two polynomials"""
        new_coeffs = [0] * (len(self.coeffs) + len(other.coeffs)- 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                new_coeffs[i+j] += a * b
        return Polynomial(new_coeffs)
    
