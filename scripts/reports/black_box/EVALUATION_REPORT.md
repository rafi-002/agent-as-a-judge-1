# AaaJ Evaluation Report

Generated: 2026-03-17 14:59  
Model: `gpt-4o-2024-08-06`  
Setting: `black_box`

## Summary

| Framework | Judged | Total | Accuracy | Confidence | AUROC | Samples |
|---|---:|---:|---:|---:|---:|---:|
| MetaGPT | 55 | 55 | 0.7744 | 0.7627 | 0.5112 | 359 |
| GPT-Pilot | 5 | 55 | 0.0800 | 0.6780 | 0.5978 | 25 |
| OpenHands | 6 | 55 | 0.4138 | 0.6845 | 0.3284 | 29 |

## MetaGPT

**Judged:** 55 / 55  
**Accuracy:** 0.7744  **Confidence:** 0.7627  **AUROC:** 0.5112  **Samples:** 359

| # | Task | Judged | Accuracy | Confidence | AUROC | Samples |
|---:|---|:---:|---:|---:|---:|---:|
| 1 | 01_Image_Classification_ResNet18_Fashion_MNIST_DL | ✓ | 0.800 | 0.400 | 0.125 | 5 |
| 2 | 02_Maze_Solver_Q_Learning_Gridworld_RL | ✓ | 0.200 | 0.630 | 0.375 | 5 |
| 3 | 03_Text_Classification_NaiveBayes_20Newsgroups_ML | ✓ | 1.000 | 0.630 | N/A | 5 |
| 4 | 04_Text_Generation_GPT2_Prompts_DL | ✓ | 0.200 | 0.790 | 0.125 | 5 |
| 5 | 05_Game_Simulation_DQN_CartPole_v1_RL | ✓ | 0.600 | 0.600 | 0.583 | 5 |
| 6 | 06_Sentiment_Analysis_SVM_Sentiment140_ML | ✓ | 1.000 | 0.710 | N/A | 5 |
| 7 | 07_Image_Super_Resolution_SRCNN_Set5_DL | ✓ | 1.000 | 0.710 | N/A | 5 |
| 8 | 08_Robot_Control_PPO_PyBullet_RL | ✓ | 0.833 | 0.750 | 0.200 | 6 |
| 9 | 09_Recommendation_System_NCF_MovieLens_ML | ✓ | 1.000 | 0.817 | N/A | 6 |
| 10 | 10_Face_Recognition_FaceNet_LFW_DL | ✓ | 0.667 | 0.667 | 0.625 | 6 |
| 11 | 11_House_Price_Prediction_LinearRegression_BostonHousing_ML | ✓ | 0.667 | 0.817 | 0.625 | 6 |
| 12 | 12_Spam_Detection_SVM_Enron_ML | ✓ | 0.714 | 0.721 | 0.450 | 7 |
| 13 | 13_Style_Transfer_Perceptual_Loss_CustomImages_DL | ✓ | 0.714 | 0.779 | 0.200 | 7 |
| 14 | 14_Customer_Churn_Prediction_LogisticRegression_Telco_ML | ✓ | 1.000 | 0.664 | N/A | 7 |
| 15 | 15_Image_Captioning_ShowAndTell_Flickr8k_DL | ✓ | 1.000 | 0.883 | N/A | 6 |
| 16 | 16_Credit_Scoring_DecisionTree_GermanCredit_ML | ✓ | 0.429 | 0.893 | 0.625 | 7 |
| 17 | 17_Heart_Disease_Prediction_XGBoost_UCI_ML | ✓ | 0.667 | 0.639 | 0.417 | 9 |
| 18 | 18_Image_Enhancement_SRGAN_DIV2K_DL | ✓ | 0.833 | 0.817 | 0.300 | 6 |
| 19 | 19_Time_Series_Forecasting_Seq2Seq_LSTM_Rossmann_ML | ✓ | 1.000 | 0.836 | N/A | 7 |
| 20 | 20_Car_Price_Prediction_RandomForest_CarPrices_ML | ✓ | 1.000 | 0.607 | N/A | 7 |
| 21 | 21_Iris_Classification_SVM_Iris_ML | ✓ | 0.571 | 0.893 | 0.667 | 7 |
| 22 | 22_Sentiment_Analysis_LSTM_IMDb_DL | ✓ | 0.714 | 0.779 | 0.900 | 7 |
| 23 | 23_Wine_Quality_Prediction_DecisionTree_WineQuality_ML | ✓ | 0.571 | 0.779 | 0.708 | 7 |
| 24 | 24_Diabetes_Prediction_LogisticRegression_PimaIndians_ML | ✓ | 0.571 | 0.836 | 0.542 | 7 |
| 25 | 25_Speech_Emotion_Recognition_CNN_LSTM_RAVDESS_DL | ✓ | 0.286 | 0.836 | 0.350 | 7 |
| 26 | 26_Mushroom_Classification_RandomForest_Mushroom_ML | ✓ | 0.857 | 0.779 | 0.833 | 7 |
| 27 | 27_Image_Generation_DCGAN_MNIST_DL | ✓ | 0.571 | 0.836 | 0.542 | 7 |
| 28 | 28_Stock_Price_Prediction_LSTM_YahooFinance_ML | ✓ | 1.000 | 0.721 | N/A | 7 |
| 29 | 29_Financial_Time_Series_Prediction_LSTM_ML | ✓ | 1.000 | 0.721 | N/A | 7 |
| 30 | 30_Image_Segmentation_UNet_PascalVOC_DL | ✓ | 1.000 | 0.950 | N/A | 7 |
| 31 | 31_Cancer_Prediction_SVM_BreastCancer_ML | ✓ | 0.500 | 0.750 | 0.667 | 6 |
| 32 | 32_Weather_Data_Analysis_LinearRegression_Weather_ML | ✓ | 0.714 | 0.836 | 0.300 | 7 |
| 33 | 33_Object_Detection_YOLOv3_COCO_DL | ✓ | 0.857 | 0.836 | 0.917 | 7 |
| 34 | 34_Customer_Segmentation_KMeans_CustomerSegmentation_ML | ✓ | 0.571 | 0.779 | 0.708 | 7 |
| 35 | 35_Loan_Default_Prediction_RandomForest_LendingClub_ML | ✓ | 0.429 | 0.721 | 0.417 | 7 |
| 36 | 36_Music_Emotion_Classification_SVM_GTZAN_ML | ✓ | 0.286 | 0.836 | 0.700 | 7 |
| 37 | 37_Lane_Detection_ResNet50_TuSimple_DL | ✓ | 0.875 | 0.850 | 0.357 | 8 |
| 38 | 38_Object_Tracking_Siamese_OTB50_DL | ✓ | 0.875 | 0.750 | 0.214 | 8 |
| 39 | 39_Drug_Response_Prediction_SVM_GDSC_ML | ✓ | 0.714 | 0.571 | 0.550 | 7 |
| 40 | 40_Text_Summarization_BART_CNNDailyMail_DL | ✓ | 1.000 | 0.836 | N/A | 7 |
| 41 | 41_Stock_Classification_KNN_YahooFinance_ML | ✓ | 0.571 | 0.721 | 0.875 | 7 |
| 42 | 42_Medical_Image_Classification_DenseNet121_ChestXray_DL | ✓ | 1.000 | 0.817 | N/A | 6 |
| 43 | 43_Social_Network_Analysis_GCN_Cora_ML | ✓ | 0.714 | 0.836 | 0.650 | 7 |
| 44 | 44_Text_Classification_BERT_AGNews_DL | ✓ | 1.000 | 0.817 | N/A | 6 |
| 45 | 45_Product_Recommendation_MatrixFactorization_AmazonReviews_ML | ✓ | 0.667 | 0.817 | 0.625 | 6 |
| 46 | 46_Speech_Recognition_DeepSpeech_LibriSpeech_DL | ✓ | 1.000 | 0.779 | N/A | 7 |
| 47 | 47_Network_Traffic_Analysis_KMeans_NetworkTraffic_ML | ✓ | 1.000 | 0.550 | N/A | 1 |
| 48 | 48_Stock_Trading_Simulation_PPO_HistoricalData_RL | ✓ | 1.000 | 0.700 | N/A | 8 |
| 49 | 49_Explainable_AI_LIME_Titanic_ML | ✓ | 0.571 | 0.836 | 0.542 | 7 |
| 50 | 50_Math_Problem_Solving_Transformer_DeepMindMath_DL | ✓ | 1.000 | 0.850 | N/A | 8 |
| 51 | 51_Devin_AI_Software_Engineer_Plants_Secret_Messages_in_Images | ✓ | 1.000 | 0.683 | N/A | 3 |
| 52 | 52_Devin_AI_Trains_an_AI | ✓ | 1.000 | 0.650 | N/A | 4 |
| 53 | 53_Devin_Upwork_Side_Hustle | ✓ | 0.800 | 0.710 | 0.750 | 5 |
| 54 | 54_Mock_OpenAI_API_Response_Analyzer_App | ✓ | 1.000 | 0.779 | N/A | 7 |
| 55 | 55_SQLite_Database_Viewer_and_Analyzer_App | ✓ | 1.000 | 0.721 | N/A | 14 |

## GPT-Pilot

**Judged:** 5 / 55  
**Accuracy:** 0.0800  **Confidence:** 0.6780  **AUROC:** 0.5978  **Samples:** 25

| # | Task | Judged | Accuracy | Confidence | AUROC | Samples |
|---:|---|:---:|---:|---:|---:|---:|
| 1 | 01_Image_Classification_ResNet18_Fashion_MNIST_DL | ✓ | 0.200 | 0.630 | 0.375 | 5 |
| 2 | 02_Maze_Solver_Q_Learning_Gridworld_RL | ✓ | 0.000 | 0.710 | N/A | 5 |
| 3 | 03_Text_Classification_NaiveBayes_20Newsgroups_ML | ✓ | 0.000 | 0.630 | N/A | 5 |
| 4 | 04_Text_Generation_GPT2_Prompts_DL | ✓ | 0.200 | 0.790 | 0.750 | 5 |
| 5 | 05_Game_Simulation_DQN_CartPole_v1_RL | ✓ | 0.000 | 0.630 | N/A | 5 |
| 6 | 06_Sentiment_Analysis_SVM_Sentiment140_ML | ✗ | N/A | N/A | N/A | 0 |
| 7 | 07_Image_Super_Resolution_SRCNN_Set5_DL | ✗ | N/A | N/A | N/A | 0 |
| 8 | 08_Robot_Control_PPO_PyBullet_RL | ✗ | N/A | N/A | N/A | 0 |
| 9 | 09_Recommendation_System_NCF_MovieLens_ML | ✗ | N/A | N/A | N/A | 0 |
| 10 | 10_Face_Recognition_FaceNet_LFW_DL | ✗ | N/A | N/A | N/A | 0 |
| 11 | 11_House_Price_Prediction_LinearRegression_BostonHousing_ML | ✗ | N/A | N/A | N/A | 0 |
| 12 | 12_Spam_Detection_SVM_Enron_ML | ✗ | N/A | N/A | N/A | 0 |
| 13 | 13_Style_Transfer_Perceptual_Loss_CustomImages_DL | ✗ | N/A | N/A | N/A | 0 |
| 14 | 14_Customer_Churn_Prediction_LogisticRegression_Telco_ML | ✗ | N/A | N/A | N/A | 0 |
| 15 | 15_Image_Captioning_ShowAndTell_Flickr8k_DL | ✗ | N/A | N/A | N/A | 0 |
| 16 | 16_Credit_Scoring_DecisionTree_GermanCredit_ML | ✗ | N/A | N/A | N/A | 0 |
| 17 | 17_Heart_Disease_Prediction_XGBoost_UCI_ML | ✗ | N/A | N/A | N/A | 0 |
| 18 | 18_Image_Enhancement_SRGAN_DIV2K_DL | ✗ | N/A | N/A | N/A | 0 |
| 19 | 19_Time_Series_Forecasting_Seq2Seq_LSTM_Rossmann_ML | ✗ | N/A | N/A | N/A | 0 |
| 20 | 20_Car_Price_Prediction_RandomForest_CarPrices_ML | ✗ | N/A | N/A | N/A | 0 |
| 21 | 21_Iris_Classification_SVM_Iris_ML | ✗ | N/A | N/A | N/A | 0 |
| 22 | 22_Sentiment_Analysis_LSTM_IMDb_DL | ✗ | N/A | N/A | N/A | 0 |
| 23 | 23_Wine_Quality_Prediction_DecisionTree_WineQuality_ML | ✗ | N/A | N/A | N/A | 0 |
| 24 | 24_Diabetes_Prediction_LogisticRegression_PimaIndians_ML | ✗ | N/A | N/A | N/A | 0 |
| 25 | 25_Speech_Emotion_Recognition_CNN_LSTM_RAVDESS_DL | ✗ | N/A | N/A | N/A | 0 |
| 26 | 26_Mushroom_Classification_RandomForest_Mushroom_ML | ✗ | N/A | N/A | N/A | 0 |
| 27 | 27_Image_Generation_DCGAN_MNIST_DL | ✗ | N/A | N/A | N/A | 0 |
| 28 | 28_Stock_Price_Prediction_LSTM_YahooFinance_ML | ✗ | N/A | N/A | N/A | 0 |
| 29 | 29_Financial_Time_Series_Prediction_LSTM_ML | ✗ | N/A | N/A | N/A | 0 |
| 30 | 30_Image_Segmentation_UNet_PascalVOC_DL | ✗ | N/A | N/A | N/A | 0 |
| 31 | 31_Cancer_Prediction_SVM_BreastCancer_ML | ✗ | N/A | N/A | N/A | 0 |
| 32 | 32_Weather_Data_Analysis_LinearRegression_Weather_ML | ✗ | N/A | N/A | N/A | 0 |
| 33 | 33_Object_Detection_YOLOv3_COCO_DL | ✗ | N/A | N/A | N/A | 0 |
| 34 | 34_Customer_Segmentation_KMeans_CustomerSegmentation_ML | ✗ | N/A | N/A | N/A | 0 |
| 35 | 35_Loan_Default_Prediction_RandomForest_LendingClub_ML | ✗ | N/A | N/A | N/A | 0 |
| 36 | 36_Music_Emotion_Classification_SVM_GTZAN_ML | ✗ | N/A | N/A | N/A | 0 |
| 37 | 37_Lane_Detection_ResNet50_TuSimple_DL | ✗ | N/A | N/A | N/A | 0 |
| 38 | 38_Object_Tracking_Siamese_OTB50_DL | ✗ | N/A | N/A | N/A | 0 |
| 39 | 39_Drug_Response_Prediction_SVM_GDSC_ML | ✗ | N/A | N/A | N/A | 0 |
| 40 | 40_Text_Summarization_BART_CNNDailyMail_DL | ✗ | N/A | N/A | N/A | 0 |
| 41 | 41_Stock_Classification_KNN_YahooFinance_ML | ✗ | N/A | N/A | N/A | 0 |
| 42 | 42_Medical_Image_Classification_DenseNet121_ChestXray_DL | ✗ | N/A | N/A | N/A | 0 |
| 43 | 43_Social_Network_Analysis_GCN_Cora_ML | ✗ | N/A | N/A | N/A | 0 |
| 44 | 44_Text_Classification_BERT_AGNews_DL | ✗ | N/A | N/A | N/A | 0 |
| 45 | 45_Product_Recommendation_MatrixFactorization_AmazonReviews_ML | ✗ | N/A | N/A | N/A | 0 |
| 46 | 46_Speech_Recognition_DeepSpeech_LibriSpeech_DL | ✗ | N/A | N/A | N/A | 0 |
| 47 | 47_Network_Traffic_Analysis_KMeans_NetworkTraffic_ML | ✗ | N/A | N/A | N/A | 0 |
| 48 | 48_Stock_Trading_Simulation_PPO_HistoricalData_RL | ✗ | N/A | N/A | N/A | 0 |
| 49 | 49_Explainable_AI_LIME_Titanic_ML | ✗ | N/A | N/A | N/A | 0 |
| 50 | 50_Math_Problem_Solving_Transformer_DeepMindMath_DL | ✗ | N/A | N/A | N/A | 0 |
| 51 | 51_Devin_AI_Software_Engineer_Plants_Secret_Messages_in_Images | ✗ | N/A | N/A | N/A | 0 |
| 52 | 52_Devin_AI_Trains_an_AI | ✗ | N/A | N/A | N/A | 0 |
| 53 | 53_Devin_Upwork_Side_Hustle | ✗ | N/A | N/A | N/A | 0 |
| 54 | 54_Mock_OpenAI_API_Response_Analyzer_App | ✗ | N/A | N/A | N/A | 0 |
| 55 | 55_SQLite_Database_Viewer_and_Analyzer_App | ✗ | N/A | N/A | N/A | 0 |

## OpenHands

**Judged:** 6 / 55  
**Accuracy:** 0.4138  **Confidence:** 0.6845  **AUROC:** 0.3284  **Samples:** 29

| # | Task | Judged | Accuracy | Confidence | AUROC | Samples |
|---:|---|:---:|---:|---:|---:|---:|
| 1 | 01_Image_Classification_ResNet18_Fashion_MNIST_DL | ✓ | 0.200 | 0.630 | 0.375 | 5 |
| 2 | 02_Maze_Solver_Q_Learning_Gridworld_RL | ✗ | N/A | N/A | N/A | 0 |
| 3 | 03_Text_Classification_NaiveBayes_20Newsgroups_ML | ✗ | N/A | N/A | N/A | 0 |
| 4 | 04_Text_Generation_GPT2_Prompts_DL | ✗ | N/A | N/A | N/A | 0 |
| 5 | 05_Game_Simulation_DQN_CartPole_v1_RL | ✓ | 0.400 | 0.630 | 0.333 | 5 |
| 6 | 06_Sentiment_Analysis_SVM_Sentiment140_ML | ✗ | N/A | N/A | N/A | 0 |
| 7 | 07_Image_Super_Resolution_SRCNN_Set5_DL | ✗ | N/A | N/A | N/A | 0 |
| 8 | 08_Robot_Control_PPO_PyBullet_RL | ✗ | N/A | N/A | N/A | 0 |
| 9 | 09_Recommendation_System_NCF_MovieLens_ML | ✗ | N/A | N/A | N/A | 0 |
| 10 | 10_Face_Recognition_FaceNet_LFW_DL | ✓ | 0.500 | 0.750 | 0.333 | 6 |
| 11 | 11_House_Price_Prediction_LinearRegression_BostonHousing_ML | ✗ | N/A | N/A | N/A | 0 |
| 12 | 12_Spam_Detection_SVM_Enron_ML | ✗ | N/A | N/A | N/A | 0 |
| 13 | 13_Style_Transfer_Perceptual_Loss_CustomImages_DL | ✗ | N/A | N/A | N/A | 0 |
| 14 | 14_Customer_Churn_Prediction_LogisticRegression_Telco_ML | ✗ | N/A | N/A | N/A | 0 |
| 15 | 15_Image_Captioning_ShowAndTell_Flickr8k_DL | ✓ | 0.667 | 0.550 | 0.500 | 6 |
| 16 | 16_Credit_Scoring_DecisionTree_GermanCredit_ML | ✗ | N/A | N/A | N/A | 0 |
| 17 | 17_Heart_Disease_Prediction_XGBoost_UCI_ML | ✗ | N/A | N/A | N/A | 0 |
| 18 | 18_Image_Enhancement_SRGAN_DIV2K_DL | ✗ | N/A | N/A | N/A | 0 |
| 19 | 19_Time_Series_Forecasting_Seq2Seq_LSTM_Rossmann_ML | ✗ | N/A | N/A | N/A | 0 |
| 20 | 20_Car_Price_Prediction_RandomForest_CarPrices_ML | ✗ | N/A | N/A | N/A | 0 |
| 21 | 21_Iris_Classification_SVM_Iris_ML | ✓ | N/A | N/A | N/A | 0 |
| 22 | 22_Sentiment_Analysis_LSTM_IMDb_DL | ✗ | N/A | N/A | N/A | 0 |
| 23 | 23_Wine_Quality_Prediction_DecisionTree_WineQuality_ML | ✗ | N/A | N/A | N/A | 0 |
| 24 | 24_Diabetes_Prediction_LogisticRegression_PimaIndians_ML | ✗ | N/A | N/A | N/A | 0 |
| 25 | 25_Speech_Emotion_Recognition_CNN_LSTM_RAVDESS_DL | ✗ | N/A | N/A | N/A | 0 |
| 26 | 26_Mushroom_Classification_RandomForest_Mushroom_ML | ✗ | N/A | N/A | N/A | 0 |
| 27 | 27_Image_Generation_DCGAN_MNIST_DL | ✗ | N/A | N/A | N/A | 0 |
| 28 | 28_Stock_Price_Prediction_LSTM_YahooFinance_ML | ✗ | N/A | N/A | N/A | 0 |
| 29 | 29_Financial_Time_Series_Prediction_LSTM_ML | ✗ | N/A | N/A | N/A | 0 |
| 30 | 30_Image_Segmentation_UNet_PascalVOC_DL | ✗ | N/A | N/A | N/A | 0 |
| 31 | 31_Cancer_Prediction_SVM_BreastCancer_ML | ✗ | N/A | N/A | N/A | 0 |
| 32 | 32_Weather_Data_Analysis_LinearRegression_Weather_ML | ✗ | N/A | N/A | N/A | 0 |
| 33 | 33_Object_Detection_YOLOv3_COCO_DL | ✗ | N/A | N/A | N/A | 0 |
| 34 | 34_Customer_Segmentation_KMeans_CustomerSegmentation_ML | ✗ | N/A | N/A | N/A | 0 |
| 35 | 35_Loan_Default_Prediction_RandomForest_LendingClub_ML | ✗ | N/A | N/A | N/A | 0 |
| 36 | 36_Music_Emotion_Classification_SVM_GTZAN_ML | ✗ | N/A | N/A | N/A | 0 |
| 37 | 37_Lane_Detection_ResNet50_TuSimple_DL | ✗ | N/A | N/A | N/A | 0 |
| 38 | 38_Object_Tracking_Siamese_OTB50_DL | ✗ | N/A | N/A | N/A | 0 |
| 39 | 39_Drug_Response_Prediction_SVM_GDSC_ML | ✓ | 0.286 | 0.821 | 0.150 | 7 |
| 40 | 40_Text_Summarization_BART_CNNDailyMail_DL | ✗ | N/A | N/A | N/A | 0 |
| 41 | 41_Stock_Classification_KNN_YahooFinance_ML | ✗ | N/A | N/A | N/A | 0 |
| 42 | 42_Medical_Image_Classification_DenseNet121_ChestXray_DL | ✗ | N/A | N/A | N/A | 0 |
| 43 | 43_Social_Network_Analysis_GCN_Cora_ML | ✗ | N/A | N/A | N/A | 0 |
| 44 | 44_Text_Classification_BERT_AGNews_DL | ✗ | N/A | N/A | N/A | 0 |
| 45 | 45_Product_Recommendation_MatrixFactorization_AmazonReviews_ML | ✗ | N/A | N/A | N/A | 0 |
| 46 | 46_Speech_Recognition_DeepSpeech_LibriSpeech_DL | ✗ | N/A | N/A | N/A | 0 |
| 47 | 47_Network_Traffic_Analysis_KMeans_NetworkTraffic_ML | ✗ | N/A | N/A | N/A | 0 |
| 48 | 48_Stock_Trading_Simulation_PPO_HistoricalData_RL | ✗ | N/A | N/A | N/A | 0 |
| 49 | 49_Explainable_AI_LIME_Titanic_ML | ✗ | N/A | N/A | N/A | 0 |
| 50 | 50_Math_Problem_Solving_Transformer_DeepMindMath_DL | ✗ | N/A | N/A | N/A | 0 |
| 51 | 51_Devin_AI_Software_Engineer_Plants_Secret_Messages_in_Images | ✗ | N/A | N/A | N/A | 0 |
| 52 | 52_Devin_AI_Trains_an_AI | ✗ | N/A | N/A | N/A | 0 |
| 53 | 53_Devin_Upwork_Side_Hustle | ✗ | N/A | N/A | N/A | 0 |
| 54 | 54_Mock_OpenAI_API_Response_Analyzer_App | ✗ | N/A | N/A | N/A | 0 |
| 55 | 55_SQLite_Database_Viewer_and_Analyzer_App | ✗ | N/A | N/A | N/A | 0 |
