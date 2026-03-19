from datasets import load_dataset

dataset = load_dataset("rguo12/ubuntu_dialogue_corpus", "v2.0")
train_data = dataset["train"]

print(train_data)
print("Columns:", train_data.column_names)
print("Length:", len(train_data))
