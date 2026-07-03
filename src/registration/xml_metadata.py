"""
xml_metadata.py

Extract useful metadata from DFSAR PDS4 XML files.
"""

from pathlib import Path
import xml.etree.ElementTree as ET


def strip_namespace(tag):
    """
    Remove XML namespace.
    """

    if "}" in tag:
        return tag.split("}", 1)[1]

    return tag


def parse_xml_metadata(xml_file):
    """
    Parse one DFSAR XML file.

    Returns
    -------
    dict
    """

    tree = ET.parse(xml_file)
    root = tree.getroot()

    metadata = {
        "file": str(xml_file)
    }

    for element in root.iter():

        tag = strip_namespace(element.tag)

        text = element.text

        if text is None:
            continue

        text = text.strip()

        if text == "":
            continue

        metadata[tag] = text

    return metadata


def parse_all_metadata(xml_files):
    """
    Parse all XML files.

    Parameters
    ----------
    xml_files : list

    Returns
    -------
    list
    """

    output = []

    for xml in xml_files:

        try:

            output.append(
                parse_xml_metadata(xml)
            )

            print("Parsed :", Path(xml).name)

        except Exception as e:

            print("Skipped :", Path(xml).name)
            print(e)

    return output


def print_summary(metadata_list):
    """
    Print summary.
    """

    print("\n========== XML Metadata ==========\n")

    print("Files Parsed :", len(metadata_list))

    if len(metadata_list):

        first = metadata_list[0]

        print("\nAvailable Fields\n")

        for key in sorted(first.keys()):
            print(key)

    print("\n==================================\n")