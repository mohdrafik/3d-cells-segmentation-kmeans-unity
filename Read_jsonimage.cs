using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using System.IO;
using System;



// public class VoxelMeshGenerator : MonoBehaviour
public class Read_jsonimage : MonoBehaviour

{
    private string jsonFilePath; // Path to the JSON file

    // jsonFilePath = "Assets\\data\\pdata_217071456512135513.json";

    //Debug.Log("file is read ");

    public MeshFilter meshFilter; // Reference to the MeshFilter component


    void Start()
    {
        jsonFilePath = "Assets\\data\\pdata_217071456512135513.json";

        string jsonString = File.ReadAllText(jsonFilePath);  // Read the JSON file

        // Parse the JSON data into a C# object
        JSONData jsonData = JsonUtility.FromJson<JSONData>(jsonString);

        // Extract non-zero data from the JSON object
        int[,,] voxelData = jsonData.voxelData;

        // Call a method to create mesh data from the voxel data
        CreateMeshData(voxelData);
    }

    void CreateMeshData(int[,,] voxelData)
    {
        // Create lists to store mesh data
        List<Vector3> vertices = new();
        List<int> triangles = new();

        // Loop through the voxel data to generate mesh data
        for (int x = 0; x < voxelData.GetLength(0); x++)
        {
            for (int y = 0; y < voxelData.GetLength(1); y++)
            {
                for (int z = 0; z < voxelData.GetLength(2); z++)
                {
                    if (voxelData[x, y, z] != 0)
                    {
                        // Calculate position of voxel in world space
                        Vector3 voxelPosition = new(x, y, z);

                        // Call a method to add voxel data to mesh data lists
                        AddVoxelDataToMesh(voxelPosition, vertices, triangles);
                    }
                }
            }
        }

        // Call a method to create a mesh using the generated mesh data
        CreateMesh(vertices, triangles);
    }

    void AddVoxelDataToMesh(Vector3 voxelPosition, List<Vector3> vertices, List<int> triangles)
    {
        // Generate vertices and triangles for a single voxel
        // (Example: Cube mesh generation)
        // Add vertices to vertices list
        // Add triangles to triangles list
    }

    void CreateMesh(List<Vector3> vertices, List<int> triangles)
    {
        // Create a Unity mesh object
        Mesh mesh = new();

        // Set mesh vertices and triangles
        mesh.vertices = vertices.ToArray();
        mesh.triangles = triangles.ToArray();

        // Calculate other mesh properties (e.g., normals, UVs)

        // Set the mesh filter component of the GameObject to the created mesh
        meshFilter.mesh = mesh;
    }
    
    //void Update()   // Update is called once per frame
    //{



    //}
}

[System.Serializable]
public class JSONData
{
    public int[,,] voxelData; // 3D array to store voxel data
}



/*
 using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using System.IO;
using System;



[System.Serializable]
public class DataContainer
{
    public float[][][] values;
}


public class Read_jsonimage : MonoBehaviour
{

    public GameObject voxelPrefab; // Prefab for the 3D object you want to instantiate

    void Start()
    {
        // Read data from the JSON file

        string filePath = "Assets\\data\\pdata_217071456512135513.json";

        // Debug.Log(filePath);
        // string filePath = "E:\unity_learn\unity_project1\read_webRequest_produce3dimage\Assets\data\\pdata_317060993872039273.json";

        string jsonText = File.ReadAllText(filePath);
        Debug.Log("file path printed and read in string format using jsonText as object variable  ! HI  HI HI");

        Debug.Log("Raw JSON Text: " + jsonText);
        // Parse JSON data
        float[][][] data = JsonUtility.FromJson<DataContainer>(jsonText).values;
        //float[][][] data = JsonUtility.FromJson<float[][][]>(jsonText).values;

        Debug.Log("here is total data length : ");
        //Debug.Log("data length 8000 : " + data.Length);

        // Iterate through the data
        for (int i = 0; i < data.Length; i++)
        {
            Debug.Log(i);
            float[][] row = data[i];

            for (int j = 0; j < row.Length; j++)
            {
                float[] values = row[j];

                for (int k = 0; k < values.Length; k++)
                {
                    float dataValue = values[k];

                    // Check if the value is non-zero
                    if (dataValue != 0)
                    {
                        // Instantiate a voxel at the corresponding position
                       GameObject voxel =  Instantiate(voxelPrefab, new Vector3(i, j, k), Quaternion.identity);

                        // You may want to scale or color the voxel based on the data intensity
                        voxel.transform.localScale = new Vector3(1, dataValue, 1);
                        voxel.GetComponent<Renderer>().material.color = Color.red; // Set a color based on your requirement
                    }
                }
            }
        }

        Debug.Log(" end of the start() ");
    }

    



    // Update is called once per frame
    void Update()
    {
        
    }
}


 
 
 
 */