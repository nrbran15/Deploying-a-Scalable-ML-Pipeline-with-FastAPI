# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details
Version: 1.0  |  Type: Logistic Regression  |  Date: 12/30/2026 <br><br>
This logistic regression model was created by Nicole Brannen as a student project on behalf of Udacity.
## Intended Use
The intended use of this model is to predict whether an individual earns more than $50,000 annually based on demographic and socioeconomic information provided by the Census Bureau. 
## Training Data
This model was trained on a dataset provided by Udacity, census.csv. The dataset is comprised of publicly available data from the Census Bureau.
## Evaluation Data
This model was evaluated using a testing subset of the original census.csv data. 
## Metrics
Three metrics were used to evaluate this model: Precision, Recall, and F1 Score.
The model scores are as follows:
- Precision: 0.7202
- Recall: 0.2631
- F1 Score: 0.3854
## Ethical Considerations
The data used for this model has already been desensitized by the Census Bureau and does not contain any personally identifiable information. This model is not intended to influence real-world decisions and exists solely as an educational student project. 
## Caveats and Recommendations
Based on the slice evaluation, this model has inconsistent performance across demographic groups. Further evaluation and potential model improvements may be necessary to address differences in classification performance across these groups. The recommended use for this model is for educational purposes only.