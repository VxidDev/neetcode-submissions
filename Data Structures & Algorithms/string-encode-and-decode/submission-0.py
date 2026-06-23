class Solution:
    def encode(self, strs: List[str]) -> str:
        # \2 = start of string  
        # \3 = end of string 

        encoded_char_list: List[str] = []

        for s in strs:
            encoded_char_list.append('\2')
            
            for c in s:
                encoded_char_list.append(c)

            encoded_char_list.append('\3')

        return ''.join(encoded_char_list)

    def decode(self, s: str) -> List[str]:
        decoded_list: List[str] = []

        idx: int = 0
        length = len(s)

        while idx < length:
            c = s[idx]

            if c == '\2':
                idx += 1
                string_parts: List[str] = []

                while idx < length and s[idx] != '\3':
                    string_parts.append(s[idx])
                    idx += 1 
                
                decoded_list.append(''.join(string_parts))

            idx += 1

        return decoded_list