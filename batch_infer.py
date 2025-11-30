import pandas as pd
import joblib
import time
import sys

def main(input_path, output_path):
    start = time.time()

    df = pd.read_csv(input_path)
    model = joblib.load("models/baseline.joblib")

    X = df[['x1', 'x2']]
    df['prediction'] = model.predict_proba(X)[:, 1]

    df.to_csv(output_path, index=False)

    print(f"Processed {len(df)} rows in {time.time() - start:.2f}s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])