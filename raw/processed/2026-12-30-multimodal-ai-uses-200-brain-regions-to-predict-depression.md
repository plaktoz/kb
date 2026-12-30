---
source_url: https://www.news-medical.net/news/20261230/Multimodal-AI-uses-200-brain-regions-to-predict-depression.aspx
author: Unknown
date: 2026-12-30
---

# Multimodal AI uses 200 brain regions to predict depression

Depression is a complex mental health condition associated with differences in brain structure and communication between brain regions. These patterns vary considerably among individuals, making consistent brain-based patterns difficult to identify. While clinical assessments remain essential, AI and neuroimaging offer opportunities to investigate this biological diversity.

To address this challenge, the team developed a multimodal AI framework called ROI-informed cross-modal supervised contrastive learning (RCSCL). The study was published online on October 7, 2026, in Medical Image Analysis and is scheduled to appear in volume 115 in January 2027.

The framework combines T1-weighted MRI, which reveals brain anatomy, and resting-state functional MRI (rs-fMRI), which captures spontaneous brain activity and functional connectivity. Using a standardized brain atlas, researchers extracted features from 200 cortical regions in both scans.

Unlike conventional approaches that combine whole-brain features, RCSCL incorporates regional information into structural and functional representations. It learns to bring representations from the same depression-related group closer while separating those from different groups. This strategy enables an attention-based fusion model to integrate complementary information without requiring direct matching of individual regions across imaging modalities.

The researchers evaluated RCSCL using two datasets comprising 944 participants. The Korean dataset included 500 individuals: 50 with Hamilton Depression Rating Scale (HDRS) scores of 14 or higher and 450 with lower scores. This grouping reflected depressive symptom burden for research screening, not formal diagnosis. The Japanese SRPBS dataset included 176 patients diagnosed with major depressive disorder (MDD) and 268 healthy controls.

In separate five-fold cross-validation analyses within each dataset, adding RCSCL to the same attention-based model significantly improved AUC and AUPRC. The area under the receiver operating characteristic curve (AUC), which measures a model's ability to distinguish between groups, increased from 0.805 to 0.855 in the Korean dataset and from 0.736 to 0.766 in the Japanese dataset. The area under the precision–recall curve (AUPRC) also improved, from 0.326 to 0.410 and from 0.704 to 0.744, respectively.

Across seven fusion architectures, RCSCL consistently improved mean AUC and AUPRC, although gains varied. Not all performance measures improved. Moreover, the datasets addressed different clinical tasks, so the findings do not establish external validation for a single diagnostic target.

The team also examined which brain regions and functional connections the AI considered important. The analysis highlighted the default mode network, limbic regions, and prefrontal areas, which are associated with self-related thinking, emotional regulation, and reward processing. These findings reflect model-derived importance rather than established biological mechanisms or causal relationships.

Prof. Lee emphasized the value of examining individual brain regions: "Depression can look very different from one person to another. Because our method keeps track of individual brain regions in both types of scans, it may help researchers study how differences in brain structure and brain communication relate to depressive symptoms-including why people with similar symptoms can show different patterns of brain structure and activity."

The approach could also be extended to other mental health conditions. "The same region-by-region strategy for combining brain scans could be adapted to study other mental health conditions, such as bipolar disorder, anxiety disorders, and schizophrenia," says Prof. Lee.

However, clinical application requires further research, including prospective testing in larger, diverse populations, validation using scans from independent hospitals and equipment, and evaluation of its potential to improve clinical decision-making.

RCSCL offers a way to investigate depression's biological diversity and advance precision psychiatry. However, further validation is needed before clinical application.

Korea University College of Medicine

Byeon, J., et al. (2027) ROI-informed cross-modal supervised contrastive learning for multimodal depression classification using rs-fMRI and T1-weighted MRI. Medical Image Analysis. DOI:10.1016/j.media.2026.104350. https://www.sciencedirect.com/science/article/abs/pii/S1361841526004196.
