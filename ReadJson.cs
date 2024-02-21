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
        //public float[][][] values;  // multidimensional jagged array.
        public float[,,] values;  // multidimensional simple array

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

        Debug.Log("measureData :");

        if (measuredData != null)
        {
            Debug.Log("measuredData is NOT NUll !!!!");
            Debug.Log($"measured data:{measuredData} ");
        }
        else { Debug.Log("measuredData is NUll"); }



        if (measuredData.values != null)
        {
            Debug.Log("measuredData.values is NOT  Null !!");
            Debug.Log($"now the values: {measuredData.values}");

        }
        else { Debug.Log("measuredData.values is NUll"); }

        // PrintDimensions();   // this is the function to fetch and print the data of 3d array json file elements wise.
        PrintDataElementwise();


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

        /* if you want to consider the data as  multidimensional Array (> 3dimensional) data in the form of the jagged Array.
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

        // end of reading of the jagged array data.
        */



        // this is for reading the json file in form of the normal multidimensional Array(> 3Dimensions )Array   
        void PrintDataElementwise()
        {
            

            int dimK = measuredData.values.GetLength(0);   // return depth
            int dimX = measuredData.values.GetLength(1);  // return rows
            int dimY = measuredData.values.GetLength(2);   // return columns

            Debug.Log($"Dimensions: Depth( check 5)={dimK}, Rows(check 2)={dimX}, columns (check 3)={dimY}");
            Debug.Log("see the only the 3x3 matrix depth wise like depth: 1,2,3 ");

            string concateData = " all data ----> \n";
            string dataCopyArray = "--> ";
            float[] array = new float[15];
            int count = -1;
            for (int k = 0; k < dimK; k++)
            { count += 1;
                Debug.Log($" {measuredData.values[k,1,1]} ");
                for (int i = 0; i < dimX; i++)
                {
                    for (int j = 0; j < dimY; j++)
                    {
                        //Debug.Log($" {measuredData.values[k]} ");
                        concateData += ($"{measuredData.values[k,i,j]} ");
                        if (i ==0)
                        {
                            array[count] = measuredData.values[k, 0, j];
                            dataCopyArray += ($"{array[count]} ,");
                        }


                    }
                    concateData += ("\n ");

                }
                concateData += ("\n");
            }

            Debug.Log($" array content from : {dataCopyArray}");
            Debug.Log($"{concateData}");
        }
        


    }
}