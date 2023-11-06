using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using Newtonsoft.Json;
using TMPro;
using UnityEngine.Networking;
using System;

public class ApiCall : MonoBehaviour
{
    public class Fact 
    { 
    public string fact { get; set; }
    public string length { get; set; }
    }


    public TextMeshProUGUI text;
    
    

    // Start is called before the first frame update
    private void Start()
    {
        StartCoroutine(GetRequest("https://catfact.ninja/fact"));

    }

    // Update is called once per frame


    public void onRefresh()
    {
        Start();

    }



   IEnumerator GetRequest(String uri)
    {
        using (UnityWebRequest webRequest = UnityWebRequest.Get(uri))
        {
            yield return webRequest.SendWebRequest();
            switch(webRequest.result)
            {
                case UnityWebRequest.Result.ConnectionError:
                case UnityWebRequest.Result.DataProcessingError:
                    Debug.LogError(String.Format("something is wrong : {0}", webRequest.error));
                    break;
                case UnityWebRequest.Result.Success:
                    Fact fact = JsonConvert.DeserializeObject<Fact>(webRequest.downloadHandler.text);
                    text.text = fact.fact;
                    break;



            }


        }

    }

}
