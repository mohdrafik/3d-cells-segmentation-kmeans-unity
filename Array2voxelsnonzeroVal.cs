using UnityEngine;
using System.IO;

public class DataVisualizer : MonoBehaviour
{
    public GameObject voxelPrefab; // Prefab for the 3D object you want to instantiate

    void Start()
    {
        // Read data from the file
        string filePath = "path_to_your_data_file.csv";
        string[] lines = File.ReadAllLines(filePath);

        // Iterate through the data
        for (int i = 0; i < lines.Length; i++)
        {
            string[] values = lines[i].Split(',');

            for (int j = 0; j < values.Length; j++)
            {
                float dataValue = float.Parse(values[j]);

                // Check if the value is non-zero
                if (dataValue != 0)
                {
                    // Instantiate a voxel at the corresponding position
                    Instantiate(voxelPrefab, new Vector3(i, j, dataValue), Quaternion.identity);
                }
            }
        }
    }
}
