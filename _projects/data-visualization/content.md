## Overview

"Data Visualization" is the fifth course in my Udacity Nanodegree Program. I had used Tableau before, so I started the course with confidence.

For the project, I could choose from three datasets: flight delays, U.S. census demographics, or trending YouTube videos. I chose flight delays because I expected that dataset to be the easiest to work with. Udacity provided the data, sourced from Kaggle, which tracks the on-time performance of U.S. domestic flights in 2015.

My task was to build visualizations that tell a story. To get started, I asked three questions about the 14 airlines in the dataset:

1. What causes flight delays, and which cause has the biggest impact?
2. Do longer flights have longer delays?
3. Why do airlines cancel flights?

As I built the charts, Southwest Airlines stood out. Its late aircraft delays rose further above its own average than those of any other airline. It also accounted for the largest share of cancellations, at 18.45%. These findings prompted me to take a closer look. I built a dashboard comparing all 14 airlines, followed by a story tracing Southwest from beginning to end.

You can explore the interactive version on [Tableau Public](https://public.tableau.com/app/profile/marcella.harris2750/viz/DataVisualizationD500byMarcellaHarris/Cover).

## Analysis

The flights data was as manageable as I expected, and it contained everything I needed to answer my questions. That meant I could focus on choosing the right chart for each one.

For the first question, I compared five causes of delay across all 14 airlines. I chose a diverging bar chart, where bars extend above or below zero. In this chart, zero represents each airline's average delay, making it easy to see which causes are worse than usual and by how much.

![Diverging bar chart comparing five causes of delay across 14 airlines](../assets/img/data-visualization/delay_cause_impact_by_airlines.png)

The second question brought together three measures: distance, delay, and flight volume. A bubble chart let me show them all at once. Each bubble represents a route. Its position shows the distance and average delay, while its size represents the number of flights. I also outlined the bubbles in cream to make them easier to distinguish where they overlap.

![Bubble chart comparing flight distance with average arrival delay for each route](../assets/img/data-visualization/bubble_delay_by_dist_flight_volume.png)

The third question led to the project's most challenging chart. I chose a Sankey chart because its ribbons show how each airline's cancellations flow to a reason. Initially, I included the route for each flight, but that broke the ribbons into pieces that no longer lined up. When I hovered over one airline, ribbons belonging to another lit up as well. After some experimenting, I removed the route, and the ribbons finally matched their airlines.

![Sankey chart showing how each airline's cancellations flow to a reason](../assets/img/data-visualization/sankey_airline_cancellation.png)

Across all three charts, I also had to think about color in a new way. I had never considered colorblindness in my projects before. My first palette used gold and purple, but it did not pass the colorblindness test. Adobe's color accessibility tool made it easy to find colors that work for the most common types of colorblindness, so I used it to build a new palette.

## Results

With the three charts complete, I turned them into a Tableau story about Southwest Airlines. Each section answers one of my questions by comparing Southwest with its own average or with the industry.

### Late Aircraft Cause the Longest Delays

The story begins with the main cause of Southwest's delays. Averaged across its five delay causes, the result was 10.43 minutes. Late aircraft delays, which occur when a plane arrives late from its previous flight, averaged 27.13 minutes. That's about **16.7 minutes above Southwest's average**. No other cause came close.

![Southwest's five causes of delay compared with its own average](../assets/img/data-visualization/southwest_airlines'_delay_breakdown_story.png)

### Longer Routes Stay Closer to Zero

After looking at the causes, I wondered whether distance played a role. This led to my most surprising finding. I expected shorter routes to have smaller delays. Instead, Southwest's longest routes stayed fairly close to zero, while its most extreme delays occurred on routes of about 1,000 to 1,300 miles.

Distance didn't set Southwest apart from the industry, either. Its routes averaged 738 miles, compared with 844 miles for all airlines. Even so, its average arrival delay was 4.96 minutes, nearly the same as the overall average of 4.89 minutes.

![Southwest's routes compared by flight distance and average arrival delay](../assets/img/data-visualization/southwest_airlines'_routes_and_delays_story.png)

### More Cancellations Come From the Airline Itself

Cancellations were where Southwest differed. Weather caused 54.52% of its cancellations, close to the 54.07% industry-wide figure. So bad weather doesn't explain the difference. Problems within the airline's control caused **37.78% of Southwest's cancellations**, compared with 28.42% for all airlines. Meanwhile, National Air System issues caused only 7.70%, compared with 17.51% overall.

![Southwest's cancellations divided by reason](../assets/img/data-visualization/southwest_airlines'_cancellation_reasons_story.png)

### The Full Southwest Picture

Taken together, these findings suggest that some of Southwest's biggest challenges are closer to home than the weather. Preparing planes for their next flight more quickly could help reduce late aircraft delays. Southwest would also need to investigate the cancellations it causes itself, since the data doesn't explain what's behind them.

![Southwest's delay causes, cancellation reasons, and routes in one view](../assets/img/data-visualization/full_overview_southwest_story.png)

## Conclusion

My biggest takeaway from this project is learning how to build a story, which I had never done before. I was used to letting each chart speak for itself. Here, I had to decide what readers should see first, what should come next, and how each chart would lead to the one after it. Following one airline from beginning to end gave the charts a purpose they wouldn't have had on their own.

The confidence I had going into the course held up. Knowing Tableau already gave me a comfortable place to start, and I still came away with techniques and features that were new to me, including the story itself and the Sankey chart.

I appreciated everything I learned, but I don't feel the need to take this project any further. I set out to answer three questions about flight delays and cancellations, and the finished story answers them.
