class Solution:
    def minimumBuckets(self, street: str) -> int:
       
        bucket_count = 0
        index = 0
        street_length = len(street)
      
        while index < street_length:
            if street[index] == 'H':
                if index + 1 < street_length and street[index + 1] == '.':
                    index += 2
                    bucket_count += 1
                elif index > 0 and street[index - 1] == '.':
                    bucket_count += 1
                else:
                    return -1
          
            index += 1
      
        return bucket_count
