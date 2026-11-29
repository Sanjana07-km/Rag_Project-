import numpy as np 
from sklearn.metrics.pairwise import cosine_similarity
vector_A = np.array([[1,2]])
vector_B = np.array([[2,4]])
score = cosine_similarity(vector_A,vector_B)
print("Cosine Similarity:",score[0][0])
