import json
import logging
import math
from collections import OrderedDict

import pandas as pd
import shutil
import difflib

def load_file_content(file_path):
    """Legge il contenuto di un file e lo restituisce come lista di righe."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.readlines()

def find_differences(content1, content2):
    """Confronta due liste di righe e restituisce le differenze anche se le righe non sono allineate."""
    differences = []
    
    # Confronta le righe utilizzando difflib, che restituisce le modifiche con codici di istruzione
    diff = difflib.ndiff(content1, content2)
    
    # Itera sulle differenze
    for i, line in enumerate(diff):
        code = line[0]  # Il codice di istruzione, ad esempio '+', '-' o ' ' 
        content = line[2:]  # Il contenuto della riga senza il codice
        
        # Salva solo le righe aggiunte o rimosse
        if code == '-':
            continue
            # differences.append((i + 1, f"File1: {content}", "File2: <nessuna riga>"))
        elif code == '+':
            # differences.append((i + 1, "File1: <nessuna riga>", f"File2: {content}"))
            differences.append({content})
        elif code == '?':
            continue  # Ignora righe che servono solo per marcare spazi o modifiche minori
    
    return differences

def save_differences(differences, output_file):
    """Salva le differenze trovate in un file di output specificato."""
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in differences:
            if len(''.join(line)) < 5:
                pass
                print(''.join(line))
            else:
                f.write(f"{''.join(line)}\n")
            # if line1 is not None:
            #     f.write(f"  File1: {line1}")
            # if line2 is not None:
            #     f.write(f"  File2: {line2}")
            # f.write("\n")

def add_git_command(df: pd.DataFrame):
    df_tmp = df.__deepcopy__()
    df_tmp["Git Command"] = ""  # pre-crea la colonna come stringa
    for index, values in enumerate(df_tmp.values):
        git_command = ""
        title = values[2]
        authors_list = values[3]
        conference = values[4]
        year = values[5]
        category = values[6]
        section = values[7]
        subsection = values[8]

        short_description = values[9]

        link_paper = values[10]
        link_page = values[11]
        link_code = values[12]
        link_video = values[13]

        note = values[14]

        try:
            year_is_nan = math.isnan(float(year))
        except (TypeError, ValueError):
            year_is_nan = True

        if (category == "Papers" or category == "Surveys") and section != "Datasets":
            git_command += "- [" + title + "]"
            git_command += "(" + link_paper + ")"
            authors_list = authors_list if authors_list[0] != " " else authors_list[1:]
            git_command += " - " + authors_list + ", "
            if not isinstance(conference, float):
                git_command += conference.strip()
            if not year_is_nan:
                git_command += " " + str(int(float(year))) + "."

            if not isinstance(link_code, float):
                git_command += " [[code]](" + link_code + ")"

            if not isinstance(link_page, float):
                git_command += " [[project page]](" + link_page + ")"

            if not isinstance(link_video, float):
                git_command += " [[video]](" + link_video + ")"


        elif section == "Datasets":
            git_command += "- [" + title + "]"
            if not isinstance(link_page, float):
                git_command += "(" + link_page + ")"
            short_description = short_description if short_description[-1] != "." else short_description[:-1]
            git_command += " - " + short_description + ". "

            if not isinstance(conference, float):
                git_command += conference.strip()
            if not year_is_nan:
                git_command += " " + str(int(float(year))) + "."

            if not isinstance(link_paper, float):
                git_command += " [[paper]](" + link_paper + ")"

            if not isinstance(link_code, float):
                git_command += " [[code]](" + link_code + ")"


        elif category == "Challenges":
            git_command += "- [" + title + "]"
            if not isinstance(link_page, float):
                git_command += "(" + link_page + ")"
            short_description = short_description if short_description[-1] != "." else short_description[:-1]
            git_command += " - " + short_description + "."

        elif category == "Devices":
            git_command += "- [" + title + "]"
            if not isinstance(link_page, float):
                git_command += "(" + link_page + ")"
            if isinstance(short_description, str) and short_description.strip():
                short_description = short_description.strip()
                short_description = short_description if short_description[-1] != "." else short_description[:-1]
                git_command += " - " + short_description + "."





        df_tmp.at[index, "Git Command"] = git_command

    return df_tmp

def strip_dataframe(df):
    return df.map(lambda x: x.strip() if isinstance(x, str) else x)

class Egoindex:
    # category

    init_readme = ""
    body = ""
    final = "This is a work in progress... "

    surveys = []
    papers = OrderedDict()
    challenges = []
    devices = OrderedDict()
    device_types = [
        "Research Glasses",
        "AI / Camera Glasses",
        "AR / MR Headsets and Display Glasses",
        "Eye Trackers",
        "Wearable Cameras and Lifelogging",
        "Assistive Devices",
    ]

    # sections
    papers["Action / Activity Recognition"] = OrderedDict()
    papers["Action Anticipation"] = OrderedDict()
    papers["Multi-Modalities"] = OrderedDict()
    papers["Temporal Segmentation (Action Detection)"] = []
    papers["Retrieval"] = []
    papers["Segmentation"] = []
    papers["Video-Language"] = []
    papers["Few-Shot Action Recognition"] = []
    papers["Gaze"] = []
    papers["From Third-Person to First-Person"] = []
    papers["NeRF"] = []
    papers["User Data from an Egocentric Point of View"] = []
    papers["Localization"] = []
    papers["Privacy protection"] = []
    papers["Tracking"] = []
    papers["Social Interactions"] = []
    papers["Multiple Egocentric Tasks"] = []
    papers["Activity-context"] = []
    papers["Diffusion models"] = []
    papers["Video summarization"] = []
    papers["Applications"] = []
    papers["Human to Robot"] = []
    papers["Asssitive Egocentric Vision"] = []
    papers["Popular Architectures"] = OrderedDict()
    papers["Other EGO-Context"] = []
    papers["Datasets"] = []
    papers["Not Yet Explored Task"] = []

    # sub-sections
    papers["Action / Activity Recognition"]["Action Recognition"] = []
    papers["Action / Activity Recognition"]["Hand-Object Interactions"] = []
    papers["Action / Activity Recognition"]["Usupervised Domain Adaptation"] = []
    papers["Action / Activity Recognition"]["Domain Generalization"] = []
    papers["Action / Activity Recognition"]["Source Free Domain Adaptation"] = []
    papers["Action / Activity Recognition"]["Test Time Training (Adaptation)"] = []
    papers["Action / Activity Recognition"]["Zero-Shot Learning"] = []

    papers["Action Anticipation"]["Short-Term Action Anticipation"] = []
    papers["Action Anticipation"]["Long-Term Action Anticipation"] = []
    papers["Action Anticipation"]["Future Gaze Prediction"] = []
    papers["Action Anticipation"]["Trajectory prediction"] = []
    papers["Action Anticipation"]["Region prediction"] = []

    papers["Multi-Modalities"]["Audio-Visual"] = []
    papers["Multi-Modalities"]["Depth"] = []
    papers["Multi-Modalities"]["Thermal"] = []
    papers["Multi-Modalities"]["Event"] = []
    papers["Multi-Modalities"]["IMU"] = []

    papers["Popular Architectures"]["2D"] = []
    papers["Popular Architectures"]["3D"] = []
    papers["Popular Architectures"]["RNN"] = []
    papers["Popular Architectures"]["Transformer"] = []

    def set_surveys(
            self,
            df: pd.DataFrame
    ) -> None:
        df_tmp = df.__deepcopy__()
        df_tmp = df_tmp[df_tmp["Category"] == "Surveys"].sort_values(["Year", "Conference"], ascending=False)
        list(df_tmp["Git Command"])
        self.surveys = list(df_tmp["Git Command"])

    def set_papers(
            self,
            df: pd.DataFrame,
    ) -> None:
        df_tmp = df.__deepcopy__()
        df_tmp = df_tmp[df_tmp["Category"] == "Papers"].sort_values(["Year", "Conference"], ascending=False)

        for section in self.papers.keys():
            if isinstance(self.papers[section], list):
                # prendi ed butta dentro
                df_tmp_section = df_tmp.__deepcopy__()
                df_tmp_section = df_tmp_section[df_tmp_section["Section"] == section].sort_values(
                    ["Year", "Conference"], ascending=False)
                self.papers[section] = list(df_tmp_section["Git Command"])
            else:
                # look to the subsection
                for subsection in self.papers[section].keys():
                    if isinstance(self.papers[section][subsection], list):
                        df_tmp_section = df_tmp.__deepcopy__()
                        df_tmp_section = df_tmp_section[df_tmp_section["Sub-section"] == subsection].sort_values(
                            ["Year", "Conference"], ascending=False)
                        self.papers[section][subsection] = list(df_tmp_section["Git Command"])
                    else:
                        logging.ERROR("It should be a list")

    def set_challenges(
            self,
            df: pd.DataFrame
    ) -> None:
        df_tmp = df.__deepcopy__()
        df_tmp = df_tmp[df_tmp["Category"] == "Challenges"]
        self.challenges = list(df_tmp["Git Command"])

    def set_devices(
            self,
            df: pd.DataFrame
    ) -> None:
        df_tmp = df.__deepcopy__()
        df_tmp = df_tmp[df_tmp["Category"] == "Devices"]
        # Devices are grouped by the "Section" column (device type); rows without one go under "Other"
        groups = OrderedDict((t, []) for t in self.device_types)
        for _, row in df_tmp.iterrows():
            device_type = row["Section"] if isinstance(row["Section"], str) and row["Section"].strip() else "Other"
            groups.setdefault(device_type, []).append(row["Git Command"])
        self.devices = OrderedDict((t, items) for t, items in groups.items() if items)

    def set_init_readme(self):
        self.init_readme += "# [Egocentric Vision](https://egocentricvision.github.io/EgocentricVision/)" + \
                            "\n" + \
                            "better view here -> https://egocentricvision.github.io/EgocentricVision/" + "\n" + \
                            "\n" + "- [Surveys](#surveys)" + \
                            " \n" + "- [Papers](#papers)" + \
                            " \n" + "- [Datasets](#datasets)" + \
                            " \n" + "- [Challenges](#challenges)" + \
                            " \n" + "- [Devices](#devices)" + \
                            "\n"

    def set_body(self) -> None:

        # Surveys
        self.body += "" + "\n"
        self.body += "" + "\n"
        self.body += "" + "\n"
        self.body += "" + "\n"
        self.body += "## Surveys" + "\n"
        self.body += "" + "\n"

        for element in self.surveys:
            self.body += element + "\n"
            self.body += "" + "\n"

        # Papers
        marker_category = "##"
        marker_section = "###"
        marker_subsection = "####"

        self.body += "" + "\n"
        self.body += marker_category + " Papers" + "\n"
        self.body += "" + "\n"

        for element in self.papers.keys():
            if isinstance(self.papers[element], list):
                self.body += marker_section + " " + element + "\n"
                for paper in self.papers[element]:
                    self.body += paper + "\n"
                    self.body += "" + "\n"
            else:
                self.body += marker_section + " " + element + "\n"
                for sub_element in self.papers[element].keys():
                    if isinstance(self.papers[element][sub_element], list):
                        self.body += marker_subsection + " " + sub_element + "\n"
                        for paper in self.papers[element][sub_element]:
                            self.body += paper + "\n"
                            self.body += "" + "\n"
                    else:
                        logging.ERROR("It should be a list!!!")

        # Challenges
        self.body += "" + "\n"
        self.body += "## Challenges" + "\n"
        self.body += "" + "\n"

        for element in self.challenges:
            self.body += element + "\n"
            self.body += "" + "\n"

        # Devices
        self.body += "" + "\n"
        self.body += "## Devices" + "\n"
        self.body += "" + "\n"

        for device_type, items in self.devices.items():
            self.body += "### " + device_type + "\n"
            for element in items:
                self.body += element + "\n"
                self.body += "" + "\n"


def safe_year(value):
    try:
        if pd.isna(value):
            return ''
        return str(int(float(value)))
    except (TypeError, ValueError):
        return ''


def build_recent_json(df, path='./recent.json', n=8):
    """Writes the N most recently submitted entries (by 'Informazioni cronologiche')
    as a small JSON file the homepage fetches to show a "Recently added" highlight.
    Rows with a missing/unparseable timestamp are skipped -- there's no reliable way
    to rank them, and most of the historic rows predate this column being filled in."""
    df_recent = df.copy()
    # Google Form timestamps come as "14/04/2026 11.37.39" or "23/11/2024, 18:05:30": normalise before parsing
    timestamps = (df_recent['Informazioni cronologiche'].astype(str)
                  .str.replace(',', '', regex=False)
                  .str.replace(r'(\d{1,2})\.(\d{2})\.(\d{2})$', r'\1:\2:\3', regex=True))
    df_recent['_ts'] = pd.to_datetime(timestamps, format='mixed', dayfirst=True, errors='coerce')
    df_recent = df_recent.dropna(subset=['_ts']).sort_values('_ts', ascending=False)

    items = []
    seen = set()
    for _, row in df_recent.iterrows():
        title = row.get('Title')
        if not isinstance(title, str) or not title.strip() or title.strip() in seen:
            continue
        seen.add(title.strip())
        authors = row.get('Author list')
        authors = authors.strip() if isinstance(authors, str) else ''
        conference = row.get('Conference')
        conference = conference.strip() if isinstance(conference, str) else ''
        link_paper = row.get('Link paper')
        link_page = row.get('Link page')
        link = link_paper if isinstance(link_paper, str) and link_paper.strip() else link_page
        items.append({
            'title': title.strip(),
            'authors': authors,
            'conference': conference,
            'year': safe_year(row.get('Year')),
            'link': link.strip() if isinstance(link, str) else '',
        })
        if len(items) == n:
            break

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=2)



def main():
    df = pd.read_csv('egodata.csv')
    df = strip_dataframe(df)
    df = add_git_command(df)

    egoindex = Egoindex()
    egoindex.set_surveys(df=df)
    egoindex.set_papers(df=df)
    egoindex.set_challenges(df=df)
    egoindex.set_devices(df=df)

    egoindex.set_init_readme()

    print(egoindex.init_readme)
    egoindex.set_body()
    print(egoindex.body)

    readme = egoindex.init_readme + egoindex.body + egoindex.final

    # Store the OLD README.md -> README_OLD.md
    shutil.copyfile('./README.md', './README_OLD.md')

    # Update the current README.md file
    with open("./README.md", 'w') as file:
        # Write the content to the file
        file.write(readme)

    # Compute the difference 
    content1 = load_file_content('./README_OLD.md')
    content2 = load_file_content('./README.md')

    # Trova le differenze
    differences = find_differences(content1, content2)

    # Salva le differenze nel file di output
    save_differences(differences, './PAPERS_ADDED.md')
    print(f"Differenze salvate in './PAPERS_ADDED.md'")

    build_recent_json(df)
    print("Recently-added highlights written to ./recent.json")


if __name__ == '__main__':
    main()
