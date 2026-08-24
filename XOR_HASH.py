def xor_hash(a_value, block_size=4):
    value_size  = len(a_value)
    padding     = value_size % block_size
    padding     = 0 if padding == 0 else block_size - padding
    value_size  = value_size + padding
    
    if (padding != 0):
        a_value += b'\x00' * padding
    
    #print (a_value)
    retval = bytearray(bytes(block_size))
    print (retval.hex())
 
    for a_block in range(1, value_size, block_size):
        a_block = a_value[(a_block-1):(a_block+block_size-1)]
        #print(a_block.hex())
        
        for i in range(0, block_size):
            retval[i] = retval[i] ^ a_block[i] #xor
            print (retval[i])
    return retval
 
if (__name__ == "__main__"):
    a_value = bytearray('VKU', encoding="utf-8")
    a_hash  = xor_hash(a_value)
    print(a_hash)
    print(''.join(["%0.2x" % a_byte for a_byte in a_hash]))
