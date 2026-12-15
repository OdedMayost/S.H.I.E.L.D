using System;
using System.IO;

namespace S.H.I.E.L.D_Server
{
    public static class GlobalVariables
    {
        public static int Port { get; set; } = 1234;
        public static int IDPacket { get; set; } = 1;
        public static readonly object LockIDPacket = new object();

        // Model files are read from the ModelFiles folder next to the executable
        // (the project copies them to the output folder on build).
        private static readonly string ModelFilesFolder = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "ModelFiles");
        public static string FilePathModelTree { get; set; } = Path.Combine(ModelFilesFolder, "ModelTree.txt");
        public static string FilePathDataSource { get; set; } = Path.Combine(ModelFilesFolder, "CICIDS2017.csv");
    }
}
