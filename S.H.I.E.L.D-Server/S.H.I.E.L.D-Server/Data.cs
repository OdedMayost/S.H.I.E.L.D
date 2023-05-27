using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace S.H.I.E.L.D_Server
{
    public class Data
    {
        public double[] ClassificationData;
        private List<string> ClassifiedData;

        public Data (double[] ClassificationData, List<string> ClassifiedData)
        {
            this.ClassificationData = ClassificationData;
            this.ClassifiedData = ClassifiedData;
        }

        public string[] GetClassifiedData(string predictedLabel)
        {
            for (int index = 0; index < ClassificationData.Length; index++)
            {
                ClassifiedData.Add(ClassificationData[index].ToString());
            }
            ClassifiedData.Add(predictedLabel);

            return ClassifiedData.ToArray();
        }
    }
}
