class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            for j in i:
                res+=j
            res+="`"
        return res
    def decode(self, s: str) -> List[str]:
        decode=[]
        word=''
        for k in s:
            if k=='`':
                decode.append(word)
                word=''
            else:
                word+=k
        return decode