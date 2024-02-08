using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using MatFileHandler;

public class Chunk : MonoBehaviour
{
    public MeshRenderer meshRenderer;
    public MeshFilter meshFilter;

    int vertexIndex = 0;
    List<Vector3> vertices = new List<Vector3> ();
    List<int> triangles = new List<int> ();
    List<Vector2> uvs = new List<Vector2> ();

    bool [,,] voxelMap = new bool[VoxelData.ChunkWidth, VoxelData.ChunkHeight, VoxelData.ChunkWidth];
    // Start is called before the first frame update
    void Start()
    {
        ReadMatFile();
        //PopulateVoxelMap();
        CreateMeshData();
        CreateMesh();        
    }

    void ReadMatFile() {
        IMatFile matFile;
        using (var fileStream = new System.IO.FileStream("Assets/data/Tom_nucleo.mat", System.IO.FileMode.Open)) {
            var reader = new MatFileReader(fileStream);
            matFile = reader.Read();
            foreach (IVariable variable in matFile.Variables) {
                Debug.Log(variable.Name);
                var value = variable.Value;
                Debug.Log(value.Dimensions.Length);
                Debug.Log(value.Dimensions[0]);
                Debug.Log(value.Dimensions[1]);
                Debug.Log(value.Dimensions[2]);
                var doubleArray = value.ConvertToMultidimensionalDoubleArray();
                Debug.Log(doubleArray.GetLength(0));
                Debug.Log(doubleArray.GetValue(0,0,0));
                for (int y = 0; y < VoxelData.ChunkHeight; y++) {
                    for (int x = 0; x < VoxelData.ChunkWidth; x++) {
                        for (int z = 0; z < VoxelData.ChunkWidth; z++) {
                            var vv = doubleArray.GetValue(x,y,z);
                            voxelMap[x,y,z] = vv.ToString()=="1";
                        }
                    }
                }
            }
            
        }
    }

    void PopulateVoxelMap() {
        for (int y = 0; y < VoxelData.ChunkHeight; y++) {
            for (int x = 0; x < VoxelData.ChunkWidth; x++) {
                for (int z = 0; z < VoxelData.ChunkWidth; z++) {
                    voxelMap[x,y,z] = true;
                }
            }
        }
        voxelMap[0,0,0] = false;
        voxelMap[0,0,1] = false;
        voxelMap[0,1,1] = false;
    }

    void CreateMeshData() {
        for (int y = 0; y < VoxelData.ChunkHeight; y++) {
            for (int x = 0; x < VoxelData.ChunkWidth; x++) {
                for (int z = 0; z < VoxelData.ChunkWidth; z++) {
                    if (voxelMap[x,y,z]==true)
                        AddVoxelDataToChunk(new Vector3(x,y,z));
                }
            }
        }
    }

    bool CheckVoxel(Vector3 pos) {
        int x = Mathf.FloorToInt(pos.x);
        int y = Mathf.FloorToInt(pos.y);
        int z = Mathf.FloorToInt(pos.z);
        if ( x < 0 || x > VoxelData.ChunkWidth-1 || y < 0 || y > VoxelData.ChunkHeight-1 || z < 0 || z > VoxelData.ChunkWidth-1 )
            return false;
        return voxelMap[x,y,z];
    }

    void AddVoxelDataToChunk(Vector3 pos) {
        for (int p =0; p < 6; p++) {
            if (!CheckVoxel(pos+VoxelData.faceChecks[p])) {

                vertices.Add(pos+VoxelData.voxelVerts[VoxelData.voxelTris[p,0]]);
                vertices.Add(pos+VoxelData.voxelVerts[VoxelData.voxelTris[p,1]]);
                vertices.Add(pos+VoxelData.voxelVerts[VoxelData.voxelTris[p,2]]);
                vertices.Add(pos+VoxelData.voxelVerts[VoxelData.voxelTris[p,3]]);
                uvs.Add(VoxelData.voxelUvs[0]);
                uvs.Add(VoxelData.voxelUvs[1]);
                uvs.Add(VoxelData.voxelUvs[2]);
                uvs.Add(VoxelData.voxelUvs[3]);
                triangles.Add(vertexIndex);
                triangles.Add(vertexIndex+1);
                triangles.Add(vertexIndex+2);
                triangles.Add(vertexIndex+2);
                triangles.Add(vertexIndex+1);
                triangles.Add(vertexIndex+3);
                vertexIndex += 4;
                
            }
        }    
    }

    void CreateMesh() {
        Mesh mesh = new Mesh();
        mesh.indexFormat = UnityEngine.Rendering.IndexFormat.UInt32;
        mesh.vertices = vertices.ToArray();
        mesh.triangles = triangles.ToArray();
        mesh.uv = uvs.ToArray();

        mesh.RecalculateNormals();

        meshFilter.mesh = mesh;
    }

    // Update is called once per frame
    void Update()
    {
        
    }
};
