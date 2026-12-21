class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        self.l = len(strs)+1
        
        for i in strs:
            x = i+"Ruthik"
            encoded.append(x)

        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = s.split("Ruthik")


        return decoded[:-1]
