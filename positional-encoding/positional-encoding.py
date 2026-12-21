import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    pos_encoding = np.zeros((seq_len, d_model))
    i =  d_model//2 if d_model%2==0 else (d_model//2)+1
    # print(i)
    for pos in range(0, seq_len):
        for i_val in range(0,i): 
            # print(pos, i_val)
            expo = (2*i_val)/d_model
            pos_encoding[pos, 2*i_val] = np.sin(pos/(base**expo))
            if d_model%2 != 0 and (i_val*2)+1 == d_model:
                break
            pos_encoding[pos, 2*i_val+1] = np.cos(pos/(base**expo))


    return pos_encoding
            
    
