# Yeast cell tomograms: K-means segmentation using histogram informed approach on a Flask server, 3D viewing in Unity

Processing heavy 3D point cloud data and viewing it in augmented or virtual reality was too much for one PC. I split the work with a Flask server-client setup: one PC does the preprocessing and model training (K-means), then sends the segmented data to a second PC running Unity.

On a real yeast cell, K-means used only the refractive index of each voxel, and its clusters still matched the **nucleus (Dice 0.745)** and the **vacuole core (Dice 0.687)**.

![Three views of a budding yeast cell: a grey input slice, the same slice with the nucleus and vacuole clusters coloured, and a 3D rendering of both inside the cell](docs/images/segmentation-result.png)

*Input slice, K-means clusters against the reference masks, and a 3D rendering of the clusters. The rendering hides the thin blue rim at the cell edge.*

## How it works

```mermaid
flowchart LR
    subgraph PC1["PC 1: processing"]
        A[3D tomogram] --> B[K-means, 8 clusters] --> C[Segmented data] --> D[Flask server]
    end
    subgraph PC2["PC 2: visualization"]
        E[Unity client, AR/VR]
    end
    D -- JSON and MAT files --> E
```

The input is a 3D refractive-index tomogram of one budding yeast cell (201 × 201 × 201 voxels). The background voxels have values too, so the raw data fills a whole cube, with the cell embedded inside and its inner structures unclear:

![Rotating view of the raw tomogram: a solid grey cube with the yeast cell faintly visible inside](docs/images/raw-input.gif)

## Results

| Structure | Dice | Precision | Recall |
|---|---|---|---|
| Nucleus | **0.745** | 0.996 | 0.595 |
| Vacuole core | **0.687** | 0.612 | 0.783 |
| Vacuole membrane | 0.328 | 0.230 | 0.566 |

Dice measures overlap with the reference mask, where 1 is a perfect match. Each structure is compared with its best-matching cluster. This is one cell with no baseline method, and K-means starts randomly, so a new run changes the scores slightly.

## Quick start

Tested with Python 3.10 on Windows. Run everything from the repository root.

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**1. Add the input.** The real tomogram is not public. You can ask me for it by opening an issue, or create a small synthetic one:

```powershell
python make_synthetic_input.py
```

To use your own data, save it as `data/input/Tomogramma_BuddingYeastCell.mat`, with the 3D array in a variable named `Tom_RI`.

**2. Segment it.**

```powershell
python -c "from data_process import do_process; do_process('pdata')"
```

This writes JSON files to `data/processed/`, and MAT files and cluster information to `matdata/`. A 201³ tomogram needs about 500 MB of disk space.

**3. Start the server.**

```powershell
python main_flask.py
```

From the Unity PC, or any browser on the same network, open `http://<server-ip>:5000`:

| Route | Returns |
|---|---|
| `/` | Landing page |
| `/tomograms` | One segmented cluster as JSON |
| `/tomogramsmat/<id>` | A cluster as a MAT file, for an `id` listed in `matdata/file_information.json` |

**Reproduce the results.** This needs the real tomogram, because it contains the reference masks. Step 2 replaces the cluster ranges behind the table above, so restore them first:

```powershell
git restore matdata/cluster_Data_Information.json
python evaluate_clusters.py
```

## Project layout

```text
main_flask.py              Flask server
data_process.py            K-means segmentation
evaluate_clusters.py       Scores and results figure
make_input_gif.py          Rotating GIF of the raw input
make_synthetic_input.py    Small test input
templates/                 Landing page
matdata/                   Cluster information
docs/images/               README images
notebooks/                 Data exploration
experiments/               Early scripts, not part of the workflow
```

## Limitations

- The Unity AR/VR project is not in this repository, that is in seperate repo.
- MAT file names follow the order of the K-means labels, so a name does not tell you which structure is inside.
- The server has no login. Run it only on a network you trust.

## References

My papers:

1. Moh Rafik, N. Mosca, M. Nitti, P. Ferraro, and M. di Summa, "Advancing Substructure Analysis in Tomograms," in *Proc. 2024 IEEE Int. Conf. Metrology for eXtended Reality, Artificial Intelligence and Neural Engineering (MetroXRAINE)*, St Albans, U.K., 2024, pp. 475–480, doi: [10.1109/MetroXRAINE62247.2024.10795976](https://ieeexplore.ieee.org/document/10795976).
2. N. Mosca, M. di Summa, M. Rafik, V. Bianco, C. Patruno, and E. Stella, "Exploring the Microcosm: Immersive Tomographic Analysis of Specimens," in *Proc. 2024 IEEE Int. Conf. Metrology for eXtended Reality, Artificial Intelligence and Neural Engineering (MetroXRAINE)*, St Albans, U.K., 2024, pp. 470–474, doi: [10.1109/MetroXRAINE62247.2024.10796003](https://ieeexplore.ieee.org/document/10796003).

Methods used:

3. S. P. Lloyd, "Least squares quantization in PCM," *IEEE Trans. Inf. Theory*, vol. 28, no. 2, pp. 129–137, 1982.
4. D. Arthur and S. Vassilvitskii, "k-means++: The advantages of careful seeding," in *Proc. 18th Annu. ACM-SIAM Symp. Discrete Algorithms (SODA)*, 2007, pp. 1027–1035.

## License

The code is released under the [MIT License](LICENSE). The tomogram data is not included.
