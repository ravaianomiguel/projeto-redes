#!/usr/bin/env python3
import json
import xml.etree.ElementTree as ET
from xml.dom import minidom
from datetime import datetime
import argparse
import sys
import os
def convert_json_to_gexf(input_file, output_file=None):
    if isinstance(input_file, str):
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")
        print(f"Loading JSON file: {input_file}")
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON file: {e}")
        if output_file is None:
            base_name = os.path.splitext(input_file)[0]
            output_file = f"{base_name}.gexf"
    else:
        print("Processing JSON data...")
        data = input_file
        if output_file is None:
            output_file = "network.gexf"
    nodes = data.get("nodes", [])
    links = data.get("links", data.get("edges", []))
    print(f"Found {len(nodes)} nodes and {len(links)} connections")
    if not nodes:
        raise ValueError("No nodes found in JSON data. Expected 'nodes' array.")
    print("Building GEXF structure...")
    gexf = ET.Element("gexf")
    gexf.set("xmlns", "http://www.gexf.net/1.2draft")
    gexf.set("version", "1.2")
    meta = ET.SubElement(gexf, "meta")
    meta.set("lastmodifieddate", datetime.now().strftime("%Y-%m-%d"))
    creator = ET.SubElement(meta, "creator")
    creator.text = "JSON to GEXF Converter"
    graph = ET.SubElement(gexf, "graph")
    graph.set("mode", "static")
    graph.set("defaultedgetype", "undirected")
    all_attributes = set()
    for node in nodes:
        all_attributes.update(node.keys())
    node_attrs = sorted(all_attributes - {"id", "name", "label"})
    if node_attrs:
        print(f"Node attributes found: {', '.join(node_attrs)}")
        attributes = ET.SubElement(graph, "attributes")
        attributes.set("class", "node")
        for i, attr in enumerate(node_attrs):
            attr_elem = ET.SubElement(attributes, "attribute")
            attr_elem.set("id", str(i))
            attr_elem.set("title", attr)
            attr_type = "string"
            for node in nodes:
                if attr in node and node[attr] is not None:
                    if isinstance(node[attr], int):
                        attr_type = "integer"
                    elif isinstance(node[attr], float):
                        attr_type = "float"
                    break
            attr_elem.set("type", attr_type)
    print("Adding nodes...")
    nodes_elem = ET.SubElement(graph, "nodes")
    for i, node in enumerate(nodes):
        node_elem = ET.SubElement(nodes_elem, "node")
        node_id = node.get("id", i)
        node_elem.set("id", str(node_id))
        label = node.get("name") or node.get("label") or f"Node_{node_id}"
        node_elem.set("label", str(label))
        if node_attrs:
            attvalues = ET.SubElement(node_elem, "attvalues")
            for j, attr in enumerate(node_attrs):
                if attr in node and node[attr] is not None:
                    attval = ET.SubElement(attvalues, "attvalue")
                    attval.set("for", str(j))
                    attval.set("value", str(node[attr]))
    print("Adding connections...")
    edges_elem = ET.SubElement(graph, "edges")
    for i, link in enumerate(links):
        edge_elem = ET.SubElement(edges_elem, "edge")
        edge_elem.set("id", str(i))
        source = link.get("source") or link.get("from") or 0
        target = link.get("target") or link.get("to") or 1
        edge_elem.set("source", str(source))
        edge_elem.set("target", str(target))
        weight = link.get("weight") or link.get("w") or link.get("value")
        if weight is not None:
            edge_elem.set("weight", str(weight))
    print("Generating GEXF file")
    rough_string = ET.tostring(gexf, encoding='unicode')
    reparsed = minidom.parseString(rough_string)
    pretty_xml = reparsed.toprettyxml(indent="  ")

    lines = [line for line in pretty_xml.split('\n') if line.strip()]
    pretty_xml = '\n'.join(lines)
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(pretty_xml)
    except IOError as e:
        raise IOError(f"Could not write to output file: {e}")
    
    print(f"Success! GEXF file created: {output_file}")
    print(f"{len(nodes)} nodes processed")
    print(f"{len(links)} links processed")
    
    return output_file

def main():
    parser = argparse.ArgumentParser(
        description="Convert JSON network data to GEXF format for Gephi and other network analysis tools.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        'input_file',
        help='Input JSON file containing network data'
    )
    parser.add_argument(
        'output_file',
        nargs='?',
        help='Output GEXF file (default: input filename with .gexf extension)'
    )
    parser.add_argument(
        '-o', '--output',
        dest='output_file',
        help='Output GEXF file (alternative way to specify output)'
    )
    args = parser.parse_args()
    if not os.path.exists(args.input_file):
        print(f"Error: Input file '{args.input_file}' not found.")
        sys.exit(1)
    if not args.input_file.lower().endswith('.json'):
        print("Warning: Input file doesn't have .json extension")
    try:
        output_path = convert_json_to_gexf(args.input_file, args.output_file)
        print(f"\nConversion completed successfully")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
if __name__ == "__main__":
    main()