"""Build the model's training file (CICIDS2017.csv) from the original CICIDS2017 data.

Input:  Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv from the CICIDS2017 dataset
        (https://www.kaggle.com/datasets/cicdataset/cicids2017)
Output: S.H.I.E.L.D-Server/S.H.I.E.L.D-Server/ModelFiles/CICIDS2017.csv
        6 features + Classification (1 = DDoS, 0 = benign), in the original row order.

Usage:  python tools/prepare_dataset.py path/to/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv
"""
import csv
import os
import sys

FEATURES = [
    ("Destination Port", "Destination Port"),
    ("Avg Fwd Segment Size", " Avg Fwd Segment Size"),
    ("Max Packet Length", " Max Packet Length"),
    ("Min Packet Length", " Min Packet Length"),
    ("Total Length of Fwd Packets", "Total Length of Fwd Packets"),
    ("Total Length of Bwd Packets", "Total Length of Bwd Packets"),
]
OUTPUT = os.path.join(os.path.dirname(__file__), "..", "S.H.I.E.L.D-Server", "S.H.I.E.L.D-Server",
                      "ModelFiles", "CICIDS2017.csv")


def main(source):
    with open(source, newline="", encoding="utf-8", errors="replace") as f_in:
        reader = csv.reader(f_in)
        header = [h.strip() for h in next(reader)]
        index = {name: i for i, name in enumerate(header)}
        columns = [index[source_name] for source_name, _ in FEATURES]
        label_column = index["Label"]

        rows = 0
        with open(OUTPUT, "w", newline="") as f_out:
            writer = csv.writer(f_out)
            writer.writerow([out_name for _, out_name in FEATURES] + ["Classification"])
            for row in reader:
                if not row:
                    continue
                label = 0 if row[label_column].strip().upper() == "BENIGN" else 1
                writer.writerow([row[c].strip() for c in columns] + [label])
                rows += 1
    print(f"Wrote {rows} rows to {os.path.abspath(OUTPUT)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
