using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

public class JsonDataread : MonoBehaviour
{
    // Start is called before the first frame update
    void Start()
    {
        string filepath = "Assets\\data\\pdata_217071456512135513.json";
        Debug.Log($"file is read {filepath}");
        string jsonString = File.ReadAllText(filepath);

        float[] dataArray = JsonUtility.FromJson<float[]>(jsonString);

        Debug.Log($"after using the ReadAll statements here is the content of the jsonString read in text format.:{jsonString} ");

        // Display some random values
        if (dataArray != null && dataArray.Length > 0)
        {
            int randomIndex = Random.Range(0, dataArray.Length);
            float randomData = dataArray[randomIndex];
            Debug.Log("Random 3D data value: " + randomData.ToString());
        }


    }




    // Update is called once per frame
    void Update()
    {
        
    }
}
