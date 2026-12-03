## import packages
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from pathlib import Path

#### define ROOT directory as parent folder
ROOT = Path(__file__).resolve().parents[0]
DATA = ROOT / "Data Dryad" / "doi_10_5061_dryad_zpc866tdn__v20230731"


#### load the datasets retreived from Dryad repository (https://datadryad.org/stash/dataset/doi:10.5061/dryad.zpc866tdn).
#### Data were downloaded on 2026-11-13 and stored in the working folder ('DSA103_project_assignment17/sessions17-18_project/working documents/') under 'Data Dryad/doi_10_5061_dryad_zpc866tdn__v20230731/'.
mtbs_tropical_feaure_table= pd.read_csv(DATA / "mtbs_tropical_leaf_feature_table.csv")
mtbs_tropical_annotations= pd.read_table(DATA / "mtbs_tropical_annotations.tsv")
mtbs_tropical_gnps= pd.read_table(DATA / "mtbs_tropical_gnps.tsv")
species = pd.read_csv(DATA / "try_species.csv")

#### data wrangling 

# adapt the col names of mtbs_tropical_leaf_features to contain only the species name separated with an underscore.
# make a copy with float32 characters because otherwise the memory usage will be high.
mtbs_feature_clean = mtbs_tropical_feaure_table.astype('float32')
mtbs_feature_clean.columns = (
    mtbs_feature_clean.columns                          
    .astype(str)
    .str.replace(r'^[^_]*_|_[^_]*$', '', regex=True) #strip the "Sample_" and the "_leaf" part.
    .str.lower()
    .str.replace(r' ', '_', regex=True)
)

# generate the same name_format in the species data and name the column "accepted name"
species_clean = species.copy()
species_clean['accepted_name']= (
    species_clean['accepted_name']
    .astype(str)
    .str.lower()
    .str.replace(r' ','_',regex=True)
)

# drop the duplicates in the mtbs_tropical_annotations. I only want to look at the type of metabolites, not their isomers. 
annotations_nodupl = mtbs_tropical_annotations.copy()
annotations_nodupl= annotations_nodupl.drop_duplicates(subset='feature_id')


#### prepare a the dataframe for the PCA analysis:

#  function for annotating the corresponding mtbs entry (peak areas of mass spectra) to their identified metabolite (from annotations dataset)

def annotate (mtbs, annotations_nodupl): 
    mtbs_annotated= mtbs.copy()
    #add a column with index_id
    mtbs_annotated['index_id']= mtbs_annotated.index
    #add a column with the annotated metabolite structure if it is existent (otherwise nan)
    mtbs_annotated['annotated_molecular_formula'] = mtbs_annotated['index_id'].map(
    annotations_nodupl.set_index('feature_id')['structure_molecular_formula'])
    return mtbs_annotated

# function to sum all the peak areas of the same metabolite for each species.
def sum_metabolites (df): 
    df_summed_metabolites = df.groupby('annotated_molecular_formula')[
        df.columns.drop(['annotated_molecular_formula','index_id'])
    ].sum().reset_index()
    # make 'annotated molecular formula' to normal column again. 
    return df_summed_metabolites


# function to make binary matrix that assesses if a certain metabolite is presen
# t (1) or absent (0) in a certain species (threshold: 10e4). 
def transform_to_binary (df): 
    df.iloc[:, 1:] = (df.iloc[:, 1: ] >= 10e4).astype(int)
    return df

# define the new dataframes: 
mtbs_annotated = annotate(mtbs_feature_clean, annotations_nodupl)
df_summed_metabolites = sum_metabolites(mtbs_annotated)
pres_abs = transform_to_binary(df_summed_metabolites)

#### perform a PCA to asses how metabolite composition describes species

# transpose the datamatrix first to rows = plant species, columns = metabolites
pres_abs_t = pres_abs.set_index('annotated_molecular_formula').T

# define the components within the binay matrix 
X=pres_abs_t

pca=PCA(n_components=2)
pca_results=pca.fit_transform(X)

# crerate a dataframe with PCA coordinates
pca_df= pd.DataFrame(pca_results, columns=['PC1','PC2'],index = X.index)
print('Variance explained by principal components PC1 and PC2:',pca.explained_variance_ratio_*100)

# visualize the PCA 
plt.figure(figsize=(9, 7))

sns.scatterplot(data=pca_df,x="PC1",y="PC2",s=120)

plt.xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.1f}%)")
plt.ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.1f}%)")

plt.title("PCA of tropical plant species based on metabolite occurance")
plt.axhline(0, color="grey", linewidth=0.5)
plt.axvline(0, color="grey", linewidth=0.5)

plt.tight_layout()

# save the figure as png
plt.savefig(ROOT/"Generated Figures"/"PCA_analysis.png")


