# S.H.I.E.L.D

A network intrusion detection system (NIDS) that classifies each network packet as **reliable** or **malicious (DDoS)** in real time. It uses a **decision tree implemented from scratch in C#**, trained on the **CICIDS2017** dataset, and shows the results live in a Windows Forms dashboard.

Software Technician (13th grade) final project · WAN-TEC Be'eri · Nov 2022 – May 2023

![Live monitoring](docs/live-monitoring.png)

## Results

Evaluated on the held-out 20% of the data (45,149 flows):

| Accuracy | Precision | Recall | F1 |
|---|---|---|---|
| **91.1%** | 74.0% | **100%** | 85.0% |

Confusion matrix: 11,359 true positives · 29,789 true negatives · 4,001 false positives · 0 false negatives. Every DDoS flow in the test set was caught; the cost is some benign traffic flagged as malicious.

## How it works

![Architecture](docs/architecture.jpg)

- **Client** (`S.H.I.E.L.D-Client`): simulates network traffic. Every 250 ms it builds a packet with flow features (destination port, average forward segment size, max/min packet length, total forward/backward length), a source IP and a random payload, and sends it to the server over TCP.
- **Server** (`S.H.I.E.L.D-Server`):
  - **Communication:** a `TcpListener` on a background thread receives each packet and parses its header fields.
  - **Model:** the decision tree classifies the packet. The tree can be trained from the dataset or loaded from `ModelFiles/ModelTree.txt`.
  - **GUI:** three screens. *Home* (train a new tree or load the saved one) → *Statistics* (confusion matrix, accuracy, precision, recall, F1, and each feature's correlation with the label) → *Live monitoring* (start/stop capture, packets colored green/red, filter by any column).

| Home | Model statistics | Filter by column |
|---|---|---|
| ![Home](docs/home.png) | ![Statistics](docs/statistics.png) | ![Filter](docs/filter.png) |

### The decision tree (`DecisionTreeClassifier.cs`)

- Written from scratch, with no ML libraries.
- **Splits:** for each feature, the candidate thresholds are the midpoints between consecutive sorted values. The feature and threshold with the highest **information gain** (drop in Shannon entropy) are chosen, and the data is split in two.
- **Recursion** stops when a node is pure or a split would leave one side empty; the leaf gets the majority label.
- **Persistence:** the tree is saved to and loaded from a text file in pre-order.
- **Evaluation:** the data is split 80/20 into train and test sets; the server computes the confusion matrix, accuracy, precision, recall, F1 and the Pearson correlation of each feature with the label.

The approach follows *DDOS Detection System Using C4.5 Decision Tree Algorithm* (Pydipalli et al., IRJET, 2018).

## Dataset

[CICIDS2017](https://www.kaggle.com/datasets/cicdataset/cicids2017), file `Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv`: 225,745 flows (128,027 DDoS, 97,718 benign), reduced to 6 features. The data is not stored in this repository. To create the training file:

```
python tools/prepare_dataset.py path/to/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv
```

This writes `S.H.I.E.L.D-Server/S.H.I.E.L.D-Server/ModelFiles/CICIDS2017.csv`.

## Run it

Requirements: Windows, Visual Studio 2022, .NET Framework 4.7.2.

1. Create the dataset file (above). The server reads it on start-up.
2. Open `S.H.I.E.L.D-Server/S.H.I.E.L.D-Server.sln` and run it. Choose **Create Decision Tree** to train, or **Load Decision Tree** to use the saved model, then **Next**.
3. Open `S.H.I.E.L.D-Client/S.H.I.E.L.D-Client.sln` and run it (it connects to `127.0.0.1:1234`).
4. Click **start sending packets** on the client and **Start data sniffing** on the server.

## Limitations and next steps

- **Shortcut on the port feature:** in this part of CICIDS2017 the DDoS traffic targets port 80, so the trained tree relies almost only on the destination port. A next version would drop the port feature or test on other attack days to check that the model generalizes.
- **Train/test split:** `DataManager.ShuffleData` does not actually shuffle (it reassigns local references), so the 80/20 split follows the file order. A stratified, shuffled split or k-fold cross-validation would give a more reliable estimate.
- **No depth limit or pruning:** adding them (as in full C4.5) would reduce overfitting.
- **Threshold search** is O(n²) per feature; sorting once and sweeping the thresholds would make training much faster.
- The client simulates traffic. A real deployment would capture live traffic, keep state per flow and alert or block attacking hosts.
