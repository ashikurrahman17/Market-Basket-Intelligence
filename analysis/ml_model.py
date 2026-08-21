import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as plt_sns

import pandas as pd
import io
import base64
from mlxtend.frequent_patterns import apriori, association_rules

def process_market_basket(file_path, min_sup=0.01, min_conf=0.2):
    try:
        # ডেটাসেট লোড করা
        if file_path.endswith('.xlsx') or file_path.endswith('.xls'):
            df = pd.read_excel(file_path)
        else:
            df = pd.read_csv(file_path)
    except Exception as e:
        return None, None, f"Error reading file: {e}"
    
    # কলামের নাম চেক করা (Groceries dataset এর জন্য)
    required_cols = ['Member_number', 'itemDescription']
    if not all(col in df.columns for col in required_cols):
        return None, None, "Dataset must contain 'Member_number' and 'itemDescription' columns."

    df['itemDescription'] = df['itemDescription'].str.strip()
    
    # Member_number এবং itemDescription ব্যবহার করে বাস্কেট ফরম্যাট তৈরি
    basket = (df.groupby(['Member_number', 'itemDescription'])['itemDescription']
              .count().unstack().reset_index().fillna(0)
              .set_index('Member_number'))
    
    # Boolean এ কনভার্ট করা
    basket_sets = basket.map(lambda x: True if x > 0 else False)
    
    # Apriori Algorithm
    frequent_itemsets = apriori(basket_sets, min_support=min_sup, use_colnames=True)
    if frequent_itemsets.empty:
        return None, None, "No frequent itemsets found. Try lowering support threshold."
        
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_conf)
    if rules.empty:
        return None, None, "No association rules found with current thresholds."

    # রেজাল্ট ফরম্যাটিং
    rules['antecedents'] = rules['antecedents'].apply(lambda x: ', '.join(list(x)))
    rules['consequents'] = rules['consequents'].apply(lambda x: ', '.join(list(x)))
    
    rules = rules.sort_values(['lift', 'confidence'], ascending=[False, False])
    
    # গ্রাফ জেনারেশন
    fig, ax = plt.subplots(figsize=(5, 3))
    plt_sns.scatterplot(
        x="support", 
        y="confidence", 
        size="lift", 
        hue="lift", 
        data=rules.head(50), 
        palette="viridis", 
        legend=False,
        ax=ax
    )
    ax.set_title("Support vs Confidence", fontsize=10)
    ax.set_xlabel("Support", fontsize=8)
    ax.set_ylabel("Confidence", fontsize=8)
    
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', bbox_inches='tight')
    buffer.seek(0)
    
    graph_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    plt.close(fig)
    
    return rules, graph_base64, None

def get_product_recommendations(rules, product_name):
    if rules is None or rules.empty:
        return []
    
    filtered_rules = rules[rules['antecedents'].str.contains(product_name, case=False, na=False)]
    top_recommendations = filtered_rules.head(5).to_dict('records')
    return top_recommendations

def generate_business_insights(rules):
    if rules is None or rules.empty:
        return []
    
    insights = []
    
    # শীর্ষ লিফট এবং কনফিডেন্সওয়ালা টপ ৩ টি রুল নিয়ে বিজনেস ইনসাইটস তৈরি করা
    top_rules = rules.head(3).to_dict('records')
    
    for idx, r in enumerate(top_rules, 1):
        antecedent = r['antecedents']
        consequent = r['consequents']
        confidence = float(r['confidence']) * 100
        lift = float(r['lift'])
        
        insight_text = (
            f"Insight {idx}: Customers who buy [{antecedent}] are "
            f"<strong>{confidence:.1f}%</strong> likely to also purchase [{consequent}] "
            f"(Lift value: {lift:.2f}). "
            f"<em>Recommendation: Place these items in adjacent shelf spaces or create a bundled discount offer.</em>"
        )
        insights.append(insight_text)
        
    return insights