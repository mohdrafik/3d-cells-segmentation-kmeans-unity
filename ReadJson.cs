using UnityEngine;
using System.IO;
using Newtonsoft.Json;
using System;
using static ReadJson;

public class ReadJson : MonoBehaviour
{

    [System.Serializable]
    public class MeasuredData
    {
        public float[][][] values;

    }

    MeasuredData measuredData = new MeasuredData();

    //private readonly string FilePath = "E:\\unity_learn\\unity_project1\\read_webRequest_produce3dimage\\Assets\\data\\array3djson.json";
    void Start()
    {
        
        //string FilePath = "E:\\unity_learn\\unity_project1\\read_webRequest_produce3dimage\\Assets\\data\\array3djson.json";
        string FilePath = "Assets\\data\\array3djson.json";
        string JsonString = File.ReadAllText(FilePath);

        Debug.Log($"measureData :{JsonString}");
        measuredData = JsonConvert.DeserializeObject<MeasuredData>(JsonString);
        //float[][][] measuredData = JsonUtility.FromJson<float[][][]>(JsonString);
        Debug.Log("measureData :");

        if (measuredData != null)
        {
            Debug.Log("measuredData is NUll !!!!");
            Debug.Log($"measured data:{measuredData} ");      
        }
        if (measuredData.values != null) { Debug.Log("measuredData.values is Null !!");
            Debug.Log($"now the values: {measuredData.values}");
        
        }

       PrintDimensions();   // this is the function to fetch and print the data of 3d array json file elements wise.
        


        /*
        if (measuredData != null && measuredData!= null)
        {
            // Iterate through the values array
            for (int i = 0; i < measuredData.values.Length; i++)
            {
                for (int j = 0; j < measuredData.values[i].Length; j++)
                {
                    for (int k = 0; k < measuredData.values[i][j].Length; k++)
                    {
                        float value = measuredData.values[i][j][k];
                        Debug.Log($"value[{i}][{j}][{k}] = {value}");
                    }
                }
            }
        }
        */
        void PrintDimensions() 
        {
            //measuredData.values

            int dimK = measuredData.values.Length;
            int dimX = measuredData.values[1].Length;
            int dimY = measuredData.values[0][0].Length;

            Debug.Log($"Dimensions: Depth={dimK}, Rows={dimX}, columns={dimY}");
            Debug.Log("see the only the 3x3 matrix depth wise like depth: 1,2,3 ");

            string concateData = " all data ----> \n";

            for (int k = 0; k < dimK; k++)           
            {
                //Debug.Log($" {measuredData.values[k][1][1]} ");
                for (int i = 0; i < dimX; i++)
                {
                    for (int j = 0; j < dimY; j++)
                    {
                        //Debug.Log($" {measuredData.values[k]} ");
                        concateData += ($"{measuredData.values[k][i][j]} ");
                        

                    }
                    concateData += ("\n ");

                }
                concateData += ("\n");
            }
            Debug.Log($"{concateData}");
        }
        



    }

    
}