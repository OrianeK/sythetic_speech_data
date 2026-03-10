from datasets import load_dataset

dataset = load_dataset(
    "anhchanghoangsg/reddit_pushshift_dataset_cleaned",
    split="train[:1%]"
)

print(dataset.info)