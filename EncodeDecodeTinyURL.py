class Codec:
    def __init__(self):
        self.encode_map = {}
        self.decode_map = {}
        self.base = " http://tinyurl.com/"

    def encode(self, longUrl: str) -> str:
        if longUrl not in self.encode_map:
            tinyUrl = self.base + str(len(longUrl) + 1)
            self.encode_map[longUrl] = tinyUrl
            self.decode_map[tinyUrl] = longUrl
        return self.encode_map[longUrl]

    def decode(self, shortUrl: str) -> str:
        return self.decode_map[shortUrl]


url = "https://leetcode.com/problems/design-tinyurl"
codec = Codec()
print(codec.encode(url))
print(codec.decode(codec.encode(url)))
