# ChatGPT (OpenAI), 19 Dec 2026: generated feature calculations for PaySim.
import numpy as np
names=['Cash out','Amount','Sender before','Sender after','Recipient before','Recipient after','Sender gap','Recipient gap','Amount minus sender balance']
def features(c,a,b,d,e,f):
    return np.column_stack([c,a,b,d,e,f,np.round(b-a-d,2),np.round(e+a-f,2),np.round(a-b,2)])
