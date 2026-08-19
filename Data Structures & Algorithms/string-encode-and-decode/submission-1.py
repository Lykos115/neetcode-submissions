class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0: return ""
        encode = ""

        for string in strs:
            currEncode = ""
            if encode != "": encode += "&"

            if string == "": encode += "#"

            for  character in string:
                if currEncode != "": 
                    currEncode += "%" + str(ord(character))
                else:
                    currEncode += str(ord(character))
            encode += currEncode
        return encode

    def decode(self, s: str) -> List[str]:
        if s == "": return []
        encodeArr = s.split("&")
        decodedArr = []

        for encoded in encodeArr:
            encodedStrArr = encoded.split("%")
            decodedStr = ""
            for encodedChar in encodedStrArr:
                if encodedChar != "#":
                    test = int(encodedChar)
                    print(test)
                    decodedStr += chr(test)
            decodedArr.append(decodedStr)



        return decodedArr
