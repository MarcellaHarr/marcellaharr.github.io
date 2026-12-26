## Overview

“Machine Learning - Supervised” is the first half of a two-part course on supervised and unsupervised learning. It is also the fourth course in my Udacity Nanodegree Program. I completed this project because it was required for graduation. Since it was my first machine learning project, I was nervous going in. I wasn't sure how difficult it would be.

To explain supervised learning to a friend, I’d compare it to teaching with an answer key. First, I prepare the data so the model has clean information to learn from. Then, the model studies a training set that includes the correct answers. Finally, I give it a testing set it has never seen before to see how well it can predict the answers on its own.

The assigned scenario involved a fictional charity called CharityML. The charity had found that people who earn more than $50,000 are the most likely to donate. My task was to build a model that could predict who belongs to that group.

Udacity provided the data, starter code, and code for generating the charts. The dataset includes information from the 1994 U.S. Census: 45,222 records, with 13 details about each person, including age, education, occupation, and hours worked per week.

## Analysis

I worked in both Kaggle and Udacity's workspace, using Python in a Jupyter Notebook. The hardest part of preparing the data was working with capital gains and losses. Most people had a value of zero, while a few had extremely large amounts.

![Histograms of capital gain and capital loss before the transformation](../assets/img/machine-learning-supervised/supervised-skewed_distributions_of_continuous_census_data_features.png)

I used a logarithmic transformation, which shrinks very large numbers so they don't overpower everything else.

![Histograms of capital gain and capital loss after the transformation](../assets/img/machine-learning-supervised/supervised-log-transformed_distributions_of_continuous_census_data_features.png)

The idea made sense to me, but the plots did not. I couldn't look at them and instinctively know what to do next, so I trusted that the output would make sense in a later step. Looking back, the tall bar at zero was supposed to stay, and the real change was that the extreme values moved much closer to the rest.

Next, I put all the number columns on the same scale from 0 to 1 and turned categories, such as occupation, into columns of 0s and 1s. This took the data from 13 features to 103. I then used 80% of the records for training and saved 20% for testing.

Before building a real model, I needed a score to beat. The Naive Predictor simply guesses that everyone earns more than $50,000, and it had an accuracy of 0.2478 and an F-score of 0.2917. An F-score ranges from 0 to 1, and a higher score is better. These low numbers confused me at first because I thought they meant something was wrong with my test set. They were really just the starting line.

The course asked me to choose three models and research the strengths and weaknesses of each one. I enjoyed this part because I had to explain why each model was a good candidate based on what I already knew about the data.

1. **Gaussian Naive Bayes** trains very quickly and handles many features well, but it assumes the features are unrelated to each other.
2. **K-Nearest Neighbors** compares each person to the most similar people in the data, but it is slow when making predictions.
3. **Logistic Regression** is fast and easy to interpret, but it can struggle with more complicated patterns.

## Results

### Choosing the best model

![Bar charts comparing the training time, prediction time, accuracy, and F-score of the three models](../assets/img/machine-learning-supervised/supervised-performance_metrics_for_three_supervised_learning_models.png)

**Logistic Regression was the best model for this project.** It had the highest accuracy and F-score on the testing set, and it trained on all 36,177 training records in under half a second. K-Nearest Neighbors came close on accuracy, but it took almost 30 seconds to make its predictions. Gaussian Naive Bayes was fast, but it had the lowest scores of the three.

This result matched my research, which had pointed to Logistic Regression because it works well with many input features after preprocessing and one-hot encoding. It can also estimate how likely each person is to earn more than $50,000, which would help a charity decide who to contact first.

### Tuning the model

I then tested four settings to see if I could improve the model.

| Model | Accuracy | F-score |
|---|---|---|
| Naive Predictor | 0.2478 | 0.2917 |
| Logistic Regression before tuning | 0.8419 | 0.6832 |
| Logistic Regression after tuning | 0.8420 | 0.6842 |

Tuning barely changed the scores, which tells me the model was already close to its best with the settings I tried. The final model still did far better than the Naive Predictor.

### Finding the most important features

![Bar chart of the five most predictive features, which are age, hours per week, capital gain, being a husband, and being married](../assets/img/machine-learning-supervised/supervised-normalized_weights_for_first_five_most_predictive_features.png)

Before checking, I predicted that education, occupation, age, hours per week, and capital gain would matter the most. I used a separate model called a Random Forest to rank the features, and **three of my five predictions were correct**. Age ranked first, followed by hours per week and capital gain.

I was surprised that being a husband and being married ranked above education and occupation. At the time, I didn't know that married men tended to earn more than their unmarried peers. Occupation was also split into many separate columns, which may have spread out its importance. These rankings only show what helped the model make predictions and not what causes someone to earn more.

### Using fewer features

Finally, I trained the model again with only the top five features. The accuracy fell from 0.8420 to 0.7825, and the F-score fell from 0.6842 to 0.4991. I expected a drop because the model had less to work with, and the five features didn't provide enough information on their own. **Using all of the features was the better choice.**

## Conclusion

When I finished the notebook, I was surprised by how straightforward the steps were and how smoothly each one led to the next. The calculations were not the hard part for me. The hard part was understanding what the outputs meant and why each step was being done. Following the workflow to the end helped me trust the process of machine learning a bit more.

If you are nervous about your first machine learning project, I know this is easier said than done, but tell yourself that this is your opportunity to gain familiarity with the concepts and not to master them. Expecting to master everything right away only raises your anxiety and makes it harder to learn.

Since submitting this project, I have kept studying with outside resources like DataCamp. I have also been practicing how to read plots so I can look at an output and know what it is telling me.
