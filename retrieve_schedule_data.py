# %%
import pandas as pd
df = pd.read_csv("services-2026-10.csv.gz")

# %%
pd.set_option("styler.render.max_columns",1)
df.head(1000)

# %%
# Only take trains running on the 22nd of October 2026
df = df[df["Service:Date"] == "2026-10-22"]


# %%
relevant_stations = set(map(lambda s: s.upper(),"Gvc-Vb-Ypb-Ztm-Ztmo-Gd-Gdg-Wd-Vtn-Utt-Ut".split("-")))
df = df[df["Stop:Station code"].isin(relevant_stations)]
relevant_columns = [
    "Service:RDT-ID",
    "Service:Date",
    "Service:Type",
    "Service:Company",
    "Service:Train number",
    "Stop:RDT-ID",
    "Stop:Station code",
    "Stop:Station name",
    "Stop:Arrival time",
    "Stop:Departure time",
    "Stop:Planned platform"
    ]
df = df[((relevant_columns))]
print(df)