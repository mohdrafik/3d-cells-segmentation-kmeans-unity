using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

public class JsonDataread : MonoBehaviour

{
    [System.Serializable]
    public class DataObject
    {
        //public float[][][] values;
        public float[] values;
        //public float[] values;

        // public float[ ,,] weights;   3d array
    }


    DataObject dataObject = new DataObject();


    // Start is called before the first frame update

    void Start()
    {


        // <-----------------   here code for reading the json file data  and deserialize it using unity library ------------------->.

        //string filepath = "Assets\\data\\pdata_217071456512135513.json";
        //string filepath = "Assets\\data\\pdata_217071456512135513.json";
        //string filepath = "Assets\\data\\pdata_217071456512135513.json";
        string filepath = "Assets\\data\\trial1d.json";
        Debug.Log($"file is read and path is :  {filepath}");

        string jsonString = File.ReadAllText(filepath);   //  This line reads the entire contents of the JSON file specified by filepath and stores it as a string in the jsonString variable.
        Debug.Log($"after using the ReadAll statements here is the content of the jsonString read in text format.:{jsonString} ");


        DataObject dataObject = JsonUtility.FromJson<DataObject>(jsonString);    // deserialize the string data
                                                                                 //Debug.Log($"now the values from the string is assigned to the dataobject varaible of type DataObject:");

        // Assuming dataObject is an instance of DataObject with values defined as float[,,]
        int width = dataObject.values.GetLength(0);     // Length along the first dimension (X)
        Debug.Log($"rows : {width}");
        //int height = dataObject.values.GetLength(1);    // Length along the second dimension (Y)
        //int depth = dataObject.values.GetLength(2);     // Length along the third dimension (Z)

        //Debug.Log($"Width: {width}, Height: {height}, Depth: {depth}");



        //Display2darrayJson();
        //Display3darrayJson();
        Display1darrayJson(dataObject);




    }


    void Display1darrayJson(DataObject dataObject)
    {
        string outputcheck = "values one by one: ";

        for (int i = 0; i < dataObject.values.Length; i++)
        {
            //Debug.Log($"{dataObject.values[i]}");
            //outputcheck += dataObject.values[i].ToString();
            outputcheck += $"{dataObject.values[i]} ";

        }

        Debug.Log(outputcheck);
        //float[][][] dataArray = dataObject.values;

        //float[] dataArray = dataObject.values;

        //Debug.Log($" data length: dataArray.values and {dataArray} --->");


        //// Display some random values
        //if (dataArray != null && dataArray.Length > 0)
        //{
        //    int randomIndex = Random.Range(0, dataArray.Length);
        //    //float randomData = dataArray[randomIndex][randomIndex][randomIndex];
        //    float randomData = dataArray[randomIndex];
        //    Debug.Log("Random 3D data value: " + randomData.ToString());
        //}



    }

    //void Display2darrayJson()
    //{



    //}











    // Update is called once per frame
    void Update()
    {
        
    }
}