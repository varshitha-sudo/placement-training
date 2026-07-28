from transformers import AutoTokenizer, AutoModelForCausalLM
tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
model = AutoModelForCausalLM.from_pretrained("google/flan-t5-base")
prompt="""
classify the following text into positive, negative or neutral 
sentence: The delivery was late but the food was amazing
sentiment: """
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs,max_new_tokens=10)
result_text=(tokenizer.decode(outputs[0], skip_special_tokens=True))
print(result_text)


message = [
    {
        "role": "user",
        "content": """Classify the sentiment.

Examples:

Sentence: I hate Coorg!
Sentiment: NEGATIVE

Sentence: I hate flood in Coorg!
Sentiment: NEGATIVE

Sentence: The CIT is ok.
Sentiment: NEUTRAL

Now classify:

Sentence: The pork in Coorg is fantastic!
Sentiment:"""
    }
]
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)

result = generator(
    message,
    max_new_tokens=20
)

print(result[0]["generated_text"][-1]["content"])

# build a program to calculate mean, max, min using numpy
import numpy as np

data = np.array([1, 2, 3, 4, 5])
print("Mean:", np.mean(data))
print("Max:", np.max(data))
print("Min:", np.min(data))


# build a program to calculate mean, max, min using pandas
import pandas as pd

data = pd.Series([1, 2, 3, 4, 5])
print("Mean:", data.mean())
print("Max:", data.max())
print("Min:", data.min())

# build a code for matplotlib to plot a simple line graph
import matplotlib.pyplot as plt 
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.title("Simple Line Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

# building a simple code for tensorflow 
import tensorflow as tf
# Create a constant tensor
tensor = tf.constant([[1, 2], [3, 4]])
# Perform a simple operation (matrix multiplication)
result = tf.matmul(tensor, tensor)
print("Result of matrix multiplication:\n", result)