# Project_assignment17
This analysis is based on the dataset of Walker et al. (2023). The Data is provided in the Dryad repository under  https://doi.org/10.5061/dryad.zpc866tdn. Based on three datasets described below, a PCA analysis was performed, investigating the differences of metabolite occurence in tropical plant species. 

The work was based on the following folder structuring: 

Project_assignment17/

└── sessions17-18_project/

    └── working_documents/

        ├── Data_Dryad/

        │   └── doi_10_5061_dryad_zpc866tdn__v20230731/

        └── Generated_Figures/
    
# Pipeline: 

mtbs_tropical_leaf_feature_table.csv were annotated with the available metabolites identified in mtbs_tropical_annotations.tsv using the identifier feature_id. Species names were made consistent to merge the data.  Metabolite-isomers were not considered and duplicates were dropped. Peak areas corresponding to the same metabolite compound were summed. A binary matrix was generated where peak areas were converted to present/ absent (1/0) to capture the occurence of metabolites. A peakarea threshold of 10e4 was used. A PCA with two components was performed.

pca_analysis.py provides a script to perform the whole analysis at once. pca_analysis_workbook.ipynb contains additional inspection of the data, debug controls and outputs. 

Important disclaimer: The authors of the published data from Walker et al. (2023) do not describe an abundance cutoff for the performed presence/absence conversion. Therefore, I used the threshold for MS peak detection which is reported to be 10e4  in the study of Walker et al.

# Datasets

The datasets used from the Dryad repository are described as following: 

File name: mtbs_tropical_leaf_feature_table.csv

1. Number variables: 472 (samples)
2. Number observations: 64001 (MS features)
3. Variable list:
	* [all]: sample peak areas (columns) for each unique MS feature (rows)

File name: mtbs_tropical_annotations.tsv

1. Number variables: 8
2. Number observations: 44982 (annotated MS features)
3. Variable list:
	* feature_id: ID for matching to MS feature (row number in mtbs_tropical_leaf_feature_table.csv)
	* component_index: component index ID, used to link to annotated metabolite to GNPS component ID column (componentindex column in mtbs_tropical_gnps.tsv)
	* libname: quality of annotation (MS1 or ISDB)
	* structure_inchikey: annotated metabolite InChIKey
	* structure_smiles: annotated metabolite smiles
	* structure_molecular_formula: annotate metabolite molecular formula
	* structure_taxonomy_npclassifier_01pathway: annotated metabolite NP classifier assigned pathway
	* structure_taxonomy_npclassifier_02superclass: annotated metabolite NP classifier assigned superclass
	* structure_taxonomy_npclassifier_03class: annotated metabolite NP classifier assigned class

File name: try_species.csv

1. Number variables: 8
2. Number observations: 46905 (species)
3. Variable list:
	* submitted_name: Genus/species name in original dataset
	* accepted_name: Genus/species name confirmed by the Plant List
	* gni_uuid: unique species ID
	* score: name assignment score (0-1)
	* genus: genus
	* family: family
	* order: order
	* group: group
	