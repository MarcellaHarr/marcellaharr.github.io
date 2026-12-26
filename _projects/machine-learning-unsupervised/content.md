## Overview

"Machine Learning - Unsupervised" is the second half of a two-part course on supervised and unsupervised learning. It is also the fourth course in my Udacity Nanodegree Program. I felt more comfortable starting this half than I did with the first. Early on, I noticed that the steps differed from those in the supervised project. Recognizing that made the work easier to follow. Still, this project involved more steps and more code.

Supervised learning is like teaching with an answer key. Unsupervised learning, by contrast, has no answer key. Instead, the model examines a large, complex dataset, identifies patterns, and groups similar records together. Those results can be useful on their own or later become features in a supervised model.

For this project, the scenario involved a mail-order sales company in Germany planning a mail campaign. The company wanted to identify which parts of the population were most likely to buy its products. My task was to group the general population, then determine which groups the company's customers were most likely to belong to.

Udacity provided the data through its partners at Bertelsmann. The project included two datasets: one with 891,221 people from the general population and another with 191,652 of the company's customers. Both datasets contained the same 85 details about each person, including age, household income, personality traits, and neighborhood.

## Analysis

I worked mainly on my own computer, using Python in a Jupyter Notebook. When I was away from my computer, I used Kaggle. I also used Udacity's workspace to store and submit the project.

The most tedious step was converting codes that stood for missing or unknown values. Rather than leaving values blank, the datasets often used codes such as -1, 0, 9, or X. These codes also varied from one column to another. Before I converted them, the general population data appeared to have about 4.9 million missing values. After the conversion, it had about 8.4 million.

Once the missing values were visible, I removed six columns that were each missing more than 18% of their data. Then I checked how many missing values each person had. Most people had very few, but a smaller group had more than 30.

![Histogram showing that most people have few missing values, while a smaller group has more than 30](../assets/img/machine-learning-unsupervised/unsupervised-dist_of_missing_data_by_row.png)

I set aside the 95,324 people with more than 18 missing values and continued with the rest. Next, I prepared the remaining columns for the model:

1. I **converted** a text column for East and West Germany into 0s and 1s.
2. I **removed** 13 category columns that would have added too many new columns to the data.
3. I **split** six columns that each contained more than one kind of information. For example, one column became the decade a person grew up in and the cultural movement of that time.

After cleaning, I had 795,469 people and 64 features. I filled the remaining gaps with each column's median, then put every feature on the same scale.

Principal Component Analysis, or PCA, combines related features into a smaller set of new ones called components. The steps and code aligned with the concept, so this part made sense to me. I first relied on the notebook hints, then searched Google when I needed more help. I kept 33 components, which preserved about 90% of the variation in the original 64 features.

![Chart showing that 33 components explain about 90% of the variance](../assets/img/machine-learning-unsupervised/unsupervised-explained_variance_by_33_pc.png)

Finally, I used K-means clustering to sort people into groups. I tested every group count from 2 to 15 and used the score() method to measure how close people were to the center of their group. Adding more groups always brings people closer to their group centers, so I looked for the point where each additional group helped less. The curve had no sharp bend, so choosing 8 groups was a judgment call.

![Line chart showing the average distance within each group shrinking as the number of groups increases](../assets/img/machine-learning-unsupervised/unsupervised-kmeans_average_within-cluster.png)

## Results

With the general population sorted into eight groups, or clusters, I was ready to see where the company's customers fit. I couldn't predict what the code would show, so the results themselves didn't surprise me. Instead, I felt excited. Each step answered one question and led to the next.

First, I wanted to know whether customers were distributed across the clusters in the same way as the general population. To find out, I ran the customer data through the same steps I had used for the general population, then compared the results side by side.

![Bar chart comparing each cluster's share of the general population with its share of customers](../assets/img/machine-learning-unsupervised/unsupervised-population_versus_customer_cluster_proportions.png)

The chart showed a clear difference. Cluster 2 accounted for about 16% of the general population but more than 52% of the customers. Cluster 4 was also more common among customers, making up about 15% of the population and 20% of the customers. The "high_missing" label at the end of the chart refers to the people I had set aside earlier.

### Who the Customers Are

Once I knew which clusters stood out, I wanted to understand what the people in them had in common. This was the other tedious part of the project. I averaged each feature across all the cluster centers, compared each cluster with that average, then sorted the differences to identify unusually high or low features.

The work revealed two distinct patterns:

1. **The clusters with the most customers** were older, traditional, dutiful, and religious. They tended to save money and stay in their homes for a long time.
2. **The clusters with the fewest customers** were generally younger, less traditional, and less likely to save.

### What I Misread

The patterns seemed so clear that I tried to fit every cluster into one of the two groups. In doing so, I misread two clusters. I described cluster 5 as overrepresented, even though its share of customers was slightly smaller than its share of the population. I also grouped cluster 7 with the younger clusters, although its average age was close to cluster 5's. Looking back, I realized that being older and saving money did not automatically make a group more likely to buy.

### What I Would Recommend

Because age and saving habits do not tell the whole story, I would recommend that the company focus its mail campaign on the two clusters that truly stood out. Together, clusters 2 and 4 represented about 72% of the customers but only 31% of the population. Mailing to the younger clusters would likely bring in fewer buyers, so I would test a small campaign there before investing more.

## Conclusion

My biggest takeaway from this project is learning how to use PCA and K-means together. PCA reduced a large set of features to a smaller one that was easier to work with, and K-means used that smaller set to sort people into clusters. Seeing one step prepare the data for the other helped me understand why the order mattered.

Now that I have finished both halves of the course, I can say that I preferred unsupervised learning. With supervised learning, I was working toward an answer that was already known. Here, I got to let the patterns emerge and then figure out what they meant. That was also where I made my mistakes, but going back to them taught me to check my interpretation against the numbers.

If I extended this project, I would bring the two halves together. The clusters I found could become a feature in a supervised model that predicts who is likely to become a customer. That would take the project from describing the company's customers to helping it find new ones.
