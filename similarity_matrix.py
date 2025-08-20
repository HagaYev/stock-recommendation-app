import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors

# All stock tata as excel file
ALL_STOCKS_PATH = r"C:\Users\hagay\PycharmProjects\Investing_Recomandation_Project\all_stock_data.xlsx"

# Categorial split function
def split_category():
    numeric_features = [
        "fullTimeEmployees", "marketCap", "previousClose", "open", "dayHigh", "dayLow", "volume",
        "averageVolume", "trailingPE", "forwardPE", "dividendYield", "dividendRate",
        "beta", "beta3Year", "priceToBook", "bookValue", "earningsQuarterlyGrowth",
        "earningsGrowth", "revenueGrowth", "profitMargins", "operatingMargins", "grossMargins",
        "floatShares", "sharesOutstanding", "sharesShort", "shortPercentOfFloat",
        "heldPercentInsiders", "heldPercentInstitutions", "enterpriseValue",
        "priceToSalesTrailing12Months"
    ]
    categorical_features = ["exchange", "currency", "sector", "industry", "country"]
    text_features = ["shortName", "longName", "longBusinessSummary"]

    return numeric_features, categorical_features, text_features

# Prepering data function
def prepare_features(stock_df, numeric_features, categorical_features, text_features, scaler=None, ohe=None, tfidf_vectorizers=None, fit=False):
    stock_df = stock_df.copy()

    # preparing numeric features
    stock_df[numeric_features] = stock_df[numeric_features].fillna(0)
    if fit:
        scaler = MinMaxScaler()
        stock_df[numeric_features] = scaler.fit_transform(stock_df[numeric_features])
    else:
        stock_df[numeric_features] = scaler.transform(stock_df[numeric_features])

    # preparing categorical features
    if fit:
        ohe = OneHotEncoder(handle_unknown="ignore")
        cat_encoded = ohe.fit_transform(stock_df[categorical_features].fillna("Unknown"))
        cat_encoded= cat_encoded.toarray()
    else:
        cat_encoded = ohe.transform(stock_df[categorical_features].fillna("Unknown"))
        cat_encoded = cat_encoded.toarray()
    cat_cols = ohe.get_feature_names_out(categorical_features)
    cat_df = pd.DataFrame(cat_encoded, columns=cat_cols)

    # preparing text features
    text_dfs = []
    if fit:
        tfidf_vectorizers = {col: TfidfVectorizer(max_features=100) for col in text_features}
        for col in text_features:
            tfidf_matrix = tfidf_vectorizers[col].fit_transform(stock_df[col].fillna(''))
            text_dfs.append(pd.DataFrame(tfidf_matrix.toarray(), columns=[f"{col}_{i}" for i in range(tfidf_matrix.shape[1])]))
    else:
        for col in text_features:
            tfidf_matrix = tfidf_vectorizers[col].transform(stock_df[col].fillna(''))
            text_dfs.append(pd.DataFrame(tfidf_matrix.toarray(), columns=[f"{col}_{i}" for i in range(tfidf_matrix.shape[1])]))
    features_df = pd.concat([stock_df[numeric_features].reset_index(drop=True), cat_df.reset_index(drop=True)] + text_dfs, axis=1)

    return features_df, scaler, ohe, tfidf_vectorizers  # (scaler,ohe,tfidf_vectorizers)- training features to future values

def get_recommendation(user_data, all_stocks_df,similarity_metric):
    if similarity_metric not in ["cos", "comb"]:
        return "Similarity metric not correct, Choose 'cos' for cosine model or 'comb' for combined"

    numeric_features, categorical_features, text_features = split_category()

    # Create user_stock_df from portfolio tickers
    portfolio_tickers = [item["Ticker"] for item in user_data["portfolio"]]
    user_stock_df = all_stocks_df[all_stocks_df["symbol"].isin(portfolio_tickers)].reset_index(drop=True)

    # Create user_portfolio_df with Position sizes
    user_portfolio_df = pd.DataFrame(user_data["portfolio"])

    combined_df = pd.concat([all_stocks_df, user_stock_df]).reset_index(drop=True)
    combined_features_df, scaler, ohe, tfidf_vectorizers = prepare_features(
        combined_df, numeric_features, categorical_features, text_features, fit=True
    )
    all_features_df = combined_features_df.iloc[:len(all_stocks_df)].reset_index(drop=True)
    user_features_df = combined_features_df.iloc[len(all_stocks_df):].reset_index(drop=True)

    if similarity_metric == "cos":
        # Cosine similarity
        cos_sim = cosine_similarity(user_features_df, all_features_df)
        weights = user_portfolio_df["Position size"].values.reshape(-1, 1)
        final_score = (cos_sim * weights).sum(axis=0) / weights.sum()
        min_score = final_score.min()
        max_score = final_score.max()
        normalized_score = ((final_score - min_score) / (max_score - min_score)) * 100

    elif similarity_metric == "comb":
        # Cosine similarity
        cos_sim = cosine_similarity(user_features_df, all_features_df)
        weights = user_portfolio_df["Position size"].values.reshape(-1, 1)
        cos_weighted = (cos_sim * weights).sum(axis=0) / weights.sum()

        # KNN weighted
        knn = NearestNeighbors(n_neighbors=5, metric='euclidean')
        knn.fit(all_features_df)
        indices = knn.kneighbors(user_features_df, return_distance=False)
        knn_scores = np.zeros(len(all_features_df))
        for idx_list in indices:
            for idx in idx_list:
                knn_scores[idx] += 1
        knn_weighted = knn_scores / knn_scores.sum()

        # Final combined score: precented
        final_score = 0.5 * cos_weighted  + 0.5 * knn_weighted
        min_score = final_score.min()
        max_score = final_score.max()
        normalized_score = ((final_score - min_score) / (max_score - min_score))*100

    company_scores_matrix = pd.DataFrame({
        "shortName": all_stocks_df["shortName"],
        "symbol": all_stocks_df["symbol"],
        "similarity_score": normalized_score
    })
    sorted_company_scores_matrix = company_scores_matrix.sort_values(
        by="similarity_score", ascending=False
    ).reset_index(drop=True)

    recommendations = sorted_company_scores_matrix.reset_index(drop=True)

    plt.rcParams.update({'font.size': 30})
    plt.figure(figsize=(16, 16))
    plt.hist(recommendations['similarity_score'], bins=30, color='skyblue', edgecolor='black')
    plt.title(f"Distribution of Recommendation Scores for {user_data['name']}")
    plt.xlabel("Similarity Score")
    plt.ylabel("Number of companies")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()
    plt.close('all')

    return recommendations
