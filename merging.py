import os
import pandas as pd

# === CONFIG ===
image_root_folder = r"D:\finalproject\all_images"   # your main image folder
excel_file = r"D:\finalproject\cleaned_articles_no_empty_rows.xlsx"      # full dataset (CSV/Excel with article_id/id column)
output_file = r"D:\finalproject\sampled_1000_available.xlsx"

# Load Excel/CSV (adjust if your file is .xlsx instead of .csv)

df = pd.read_excel(excel_file)

# Collect available image IDs
available_images = {
    int(os.path.splitext(fname)[0]) 
    for fname in os.listdir(image_root_folder) if fname.endswith(".jpg")
}

# Filter dataset to only rows with images present
df_available = df[df['article_id'].isin(available_images)]


print(f"Original rows: {len(df)}")
print(f"Rows with available images: {len(df_available)}")

# Sample 1000 proportionally by masterCategory
sampled_df = (
    df_available
    .groupby("masterCategory", group_keys=False)
    .apply(lambda x: x.sample(frac=1000/len(df_available), random_state=42))
)

print(f"Sampled rows: {len(sampled_df)}")

# Save
sampled_df.to_excel(output_file, index=False)
print(f"✅ Saved sampled dataset to {output_file}")
