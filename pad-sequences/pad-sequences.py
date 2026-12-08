import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if len(seqs) == 0:
        return np.zeros((0,0), dtype = int)

    seqs2 = list(list())
    if max_len is not None:
        for list_arr in seqs:
            if len(list_arr) >= max_len:
                seqs2.append(list_arr[0:max_len])

            else:
                len_arr = len(list_arr)
                list_arr.extend([pad_value]*(max_len-len_arr))
                seqs2.append(list_arr)

    else:
        max_len = max(len(list_arr) for list_arr in seqs)
        for list_arr in seqs:
            len_arr = len(list_arr)
            list_arr.extend([pad_value]*(max_len-len_arr))
            seqs2.append(list_arr)
    return seqs2     

        
    
                
            
                
    