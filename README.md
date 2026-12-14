# EAPS 507 Final Project - Bi-annual highs and lows over Scandinavia

Repository of EAPS 507 Final Project



Scientific Question: Is there a trend of global warming visible in the highs and lows of temperature in a specific area?



Data Source: Copernicus Climate Data Store, https://cds.climate.copernicus.eu/datasets/insitu-gridded-observations-nordic?tab=overview



Data was downloaded from web instead of python API request. Data is in "Nordic Temp Dataset" in repository.



To run:



Run this code with your directory that contains the datasets plugged in.



xr.set\_options(use\_new\_combine\_kwarg\_defaults=True)

ds = xr.open\_mfdataset('{your directory}')



Setup:



Run "EAPS 507 Final Cleaned.ipynb" in JupyterLab with appropriate modules. See Requirements.txt.



Other Notes:



EAPS 507 Final.ipynb is in the repository for completeness and progress.



All figures generated can be found in the "Figures" folder in the repository.

