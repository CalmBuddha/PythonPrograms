class Solution:

    def encode(self, strs: list[str]) -> str:
        encode = []
        for s in strs:
            encode.append(s)
            encode.append("#")

        print(encode)
        return ''.join(encode)

    def decode(self, s: str) -> list[str]:
        builder = []
        decode = []
        for c in s:
            if c == "#":
                decode.append(''.join(builder))
                builder = []
                continue
            builder.append(c)
        
        return decode

s = Solution()
print(s.encode(["Hello","World"]))
