import json
import pandas as pd
import csv
from io import StringIO

def format_json(json_data , indent = 4):
    parsed_data = json.loads(json_data)
    formatted_data = json.dumps(parsed_data ,
                                indent = indent ,
                                ensure_ascii = False)
    return formatted_data

def validate_json(json_data):
    try:
        json.loads(json_data)
        return True , "Valid JSON"
    except json.JSONDecodeError as error:
        return False , str(error)

def minify_json(json_data):
    parsed_data = json.loads(json_data)
    minified_data = json.dumps(parsed_data ,
                               separators = ("," , ":") , 
                               ensure_ascii = False)
    return minified_data

def json_to_csv(json_data):
    parsed_data = json.loads(json_data)
    if isinstance(parsed_data , dict):
        parsed_data = [parsed_data]
    if not isinstance(parsed_data , list):
        raise ValueError("JSON must be an object or a list of objects.")
    if not parsed_data:
        raise ValueError("JSON array is empty.")
    if not all(isinstance(item , dict) for item in parsed_data):
        raise ValueError("JSON must contain objects.")
    dataframe = pd.json_normalize(parsed_data)
    return dataframe.to_csv(index=False)

def csv_to_json(csv_data):
    csv_file = StringIO(csv_data)
    reader = csv.DictReader(csv_file)
    if not reader.fieldnames:
        raise ValueError("CSV headers are missing.")
    if any(not field.strip() for field in reader.fieldnames):
        raise ValueError("CSV contains an empty column name.")
    if len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError("CSV contains duplicate column names.")
    rows = list(reader)
    if not rows:
        raise ValueError("CSV contains no data rows.")
    json_output = json.dumps(
        rows ,
        indent = 4 ,
        ensure_ascii = False)
    return json_output

def find_json_paths(json_data):
    parsed_data = json.loads(json_data)
    paths = []
    def extract_paths(data , current_path = ""):
        if isinstance(data , dict):
            for key , value in data.items():
                new_path = (
                    f"{current_path}.{key}"
                    if current_path
                    else key)
                extract_paths(value , new_path)
        elif isinstance(data , list):
            for index , value in enumerate(data):
                new_path = f"{current_path}[{index}]"
                extract_paths(value , new_path)
        else:
            paths.append({
                "path" : current_path,
                "value" : data})
    extract_paths(parsed_data)
    return paths

def compare_json(json1 , json2):
    data1 = json.loads(json1)
    data2 = json.loads(json2)
    differences = []
    def compare_values(old , new , path = "$"):
        if isinstance(old , dict) and isinstance(new , dict):
            all_keys = set(old.keys()) | set(new.keys())
            for key in sorted(all_keys):
                new_path = f"{path}.{key}"
                if key not in old:
                    differences.append({
                        "Path" : new_path ,
                        "Old Value" : "Missing" ,
                        "New Value" : new[key]})
                elif key not in new:
                    differences.append({
                        "Path" : new_path ,
                        "Old Value" : old[key] ,
                        "New Value" : "Missing"})
                else:
                    compare_values(old[key] , new[key] , new_path)
        elif isinstance(old , list) and isinstance(new , list):
            max_length = max(len(old) , len(new))
            for index in range(max_length):
                new_path = f"{path}[{index}]"
                if index >= len(old):
                    differences.append({
                        "Path" : new_path ,
                        "Old Value" : "Missing" ,
                        "New Value" : new[index]})
                elif index >= len(new):
                    differences.append({
                        "Path" : new_path ,
                        "Old Value" : old[index] ,
                        "New Value" : "Missing"})
                else:
                    compare_values(
                        old[index] ,
                        new[index] ,
                        new_path)
        elif old != new or type(old) != type(new):
            differences.append({
                "Path" : path ,
                "Old Value" : old ,
                "New Value" : new})
    compare_values(data1 , data2)
    return differences

def escape_json(json_data):
    return json.dumps(json_data , ensure_ascii = False)

def unescape_json(escaped_data):
    return json.loads(escaped_data)

def generate_json_schema(json_data):
    parsed_data = json.loads(json_data)
    def infer_schema(value):
        if isinstance(value , dict):
            properties = {
                key : infer_schema(item)
                for key , item in value.items()}
            return {
                "type" : "object" ,
                "properties" : properties ,
                "required" : list(value.keys())}

        elif isinstance(value , list):
            if not value:
                return {
                    "type" : "array" ,
                    "items" : {}}
            item_schemas = [
                infer_schema(item)
                for item in value]
            unique_schemas = []
            for schema in item_schemas:
                if schema not in unique_schemas:
                    unique_schemas.append(schema)
            if len(unique_schemas) == 1:
                items_schema = unique_schemas[0]
            else:
                items_schema = {"anyOf": unique_schemas}
            return {
                "type" : "array" ,
                "items" : items_schema}
        elif isinstance(value , bool):
            return {"type" : "boolean"}
        elif isinstance(value , int):
            return {"type": "integer"}
        elif isinstance(value , float):
            return {"type" : "number"}
        elif isinstance(value , str):
            return {"type" : "string"}
        elif value is None:
            return {"type" : "null"}
    schema = infer_schema(parsed_data)
    return json.dumps(
        schema ,
        indent = 4 ,
        ensure_ascii = False)
def analyze_json(json_data):
    parsed_data = json.loads(json_data)
    stats = {
        "Objects" : 0 ,
        "Arrays" : 0 ,
        "Keys" : 0 ,
        "Strings" : 0 ,
        "Numbers" : 0 ,
        "Booleans" : 0 ,
        "Nulls" : 0 ,
        "Max Depth" : 0}
    def analyze(value , depth = 0):
        stats["Max Depth"] = max(
            stats["Max Depth"] ,
            depth)
        if isinstance(value , dict):
            stats["Objects"] += 1
            stats["Keys"] += len(value)
            for item in value.values():
                analyze(item , depth + 1)
        elif isinstance(value , list):
            stats["Arrays"] += 1
            for item in value:
                analyze(item , depth + 1)
        elif isinstance(value , bool):
            stats["Booleans"] += 1
        elif isinstance(value , (int , float)):
            stats["Numbers"] += 1
        elif isinstance(value , str):
            stats["Strings"] += 1
        elif value is None:
            stats["Nulls"] += 1
    analyze(parsed_data)
    stats["Total Values"] = (
        stats["Strings"]
        + stats["Numbers"]
        + stats["Booleans"]
        + stats["Nulls"])
    return stats

def sort_json(json_data):
    parsed_data = json.loads(json_data)
    sorted_data = json.dumps(
        parsed_data ,
        indent = 4 ,
        ensure_ascii = False ,
        sort_keys = True)
    return sorted_data

def remove_json_key(json_data , key_to_remove):
    parsed_data = json.loads(json_data)
    def remove_key(data):
        if isinstance(data , dict):
            return {
                key : remove_key(value)
                for key , value in data.items()
                if key != key_to_remove}
        elif isinstance(data , list):
            return [
                remove_key(item)
                for item in data]
        return data
    cleaned_data = remove_key(parsed_data)
    return json.dumps(
        cleaned_data ,
        indent = 4 ,
        ensure_ascii = False)

def rename_json_key(json_data , old_key , new_key):
    parsed_data = json.loads(json_data)
    if not isinstance(old_key , str) or not isinstance(new_key , str):
        raise ValueError("Keys must be strings.")
    def rename_key(data):
        if isinstance(data, dict):
            renamed_data = {}
            for key , value in data.items():
                updated_key = (new_key if key == old_key else key)
                if updated_key in renamed_data:
                    raise ValueError(f"Key conflict detected: {updated_key}")
                renamed_data[updated_key] = rename_key(value)
            return renamed_data
        elif isinstance(data , list):
            return [
                rename_key(item)
                for item in data]
        return data
    renamed_data = rename_key(parsed_data)
    return json.dumps(
        renamed_data ,
        indent = 4 ,
        ensure_ascii = False)
def flatten_json(json_data):
    parsed_data = json.loads(json_data)
    flattened = {}
    def flatten(data , parent_key = ""):
        if isinstance(data , dict):
            if not data:
                flattened[parent_key] = {}
                return
            for key , value in data.items():
                new_key = (
                    f"{parent_key}.{key}"
                    if parent_key
                    else key)
                flatten(value, new_key)
        elif isinstance(data, list):
            if not data:
                flattened[parent_key] = []
                return
            for index , value in enumerate(data):
                new_key = f"{parent_key}[{index}]"
                flatten(value , new_key)
        else:
            flattened[parent_key] = data
    flatten(parsed_data)
    return json.dumps(
        flattened ,
        indent = 4 ,
        ensure_ascii = False)

def unflatten_json(json_data):
    import re
    parsed_data = json.loads(json_data)
    if not isinstance(parsed_data, dict):
        raise ValueError("JSON must be an object.")
    result = {}
    def parse_path(path):
        tokens = re.findall(r'[^.\[\]]+', path)
        if not tokens:
            raise ValueError("Invalid JSON path.")
        return tokens
    for path , value in parsed_data.items():
        if not isinstance(path , str) or not path:
            raise ValueError("Invalid JSON path.")
        tokens = parse_path(path)
        current = result
        for index , token in enumerate(tokens):
            is_last = index == len(tokens) - 1
            next_is_array = (
                not is_last
                and tokens[index + 1].isdigit())
            if token.isdigit():
                position = int(token)
                if not isinstance(current, list):
                    raise ValueError(f"Path conflict at: {path}")
                while len(current) <= position:
                    current.append(None)
                if is_last:
                    if current[position] is not None:
                        raise ValueError(f"Duplicate or conflicting path: {path}")
                    current[position] = value
                else:
                    if current[position] is None:
                        current[position] = ([] if next_is_array else {})
                    current = current[position]
            else:
                if not isinstance(current, dict):
                    raise ValueError(f"Path conflict at: {path}")
                if is_last:
                    if token in current:
                        raise ValueError(f"Duplicate or conflicting path: {path}")
                    current[token] = value
                else:
                    if token not in current:
                        current[token] = ([] if next_is_array else {})
                    current = current[token]
    return json.dumps(
        result ,
        indent = 4 ,
        ensure_ascii = False)

def find_duplicate_json_keys(json_data):
    duplicates = []
    def detect_duplicates(pairs):
        result = {}
        for key , value in pairs:
            if key in result:
                duplicates.append(key)
            result[key] = value
        return result
    json.loads(
        json_data ,
        object_pairs_hook = detect_duplicates)
    return list(dict.fromkeys(duplicates))

def check_json_types(json_data):
    data = json.loads(json_data)
    results = []
    def detect_types(value , path="$"):
        if isinstance(value , dict):
            results.append({
                "Path" : path ,
                "Type" : "Object"})
            for key , item in value.items():
                detect_types(item , f"{path}.{key}")
        elif isinstance(value , list):
            results.append({
                "Path" : path ,
                "Type" : "Array"})
            for index , item in enumerate(value):
                detect_types(item , f"{path}[{index}]")
        elif isinstance(value , bool):
            results.append({
                "Path" : path ,
                "Type" : "Boolean"})
        elif isinstance(value , int):
            results.append({
                "Path" : path ,
                "Type" : "Integer"})
        elif isinstance(value , float):
            results.append({
                "Path" : path ,
                "Type" : "Float"})
        elif isinstance(value , str):
            results.append({
                "Path" : path ,
                "Type" : "String"})
        elif value is None:
            results.append({
                "Path" : path ,
                "Type" : "Null"})
    detect_types(data)
    return results

def extract_json_arrays(json_data):
    data = json.loads(json_data)
    arrays = []
    def extract(value , path="$"):
        if isinstance(value , dict):
            for key , item in value.items():
                extract(item , f"{path}.{key}")
        elif isinstance(value , list):
            arrays.append({
                "Path" : path ,
                "Values" : json.dumps(
                    value ,
                    ensure_ascii = False) ,
                "Length" : len(value)})
            for index , item in enumerate(value):
                extract(item , f"{path}[{index}]")
    extract(data)
    return arrays

def extract_json_objects(json_data):
    data = json.loads(json_data)
    objects = []
    def extract(value , path="$"):
        if isinstance(value , dict):
            objects.append({
                "Path" : path ,
                "Keys" : len(value) ,
                "Content" : json.dumps(
                    value ,
                    ensure_ascii = False)})
            for key , item in value.items():
                extract(item , f"{path}.{key}")
        elif isinstance(value , list):
            for index , item in enumerate(value):
                extract(item , f"{path}[{index}]")
    extract(data)
    return objects

def find_json_value(json_data , target_value):
    data = json.loads(json_data)
    results = []
    def search(value , path="$"):
        if isinstance(value , dict):
            for key , item in value.items():
                search(item , f"{path}.{key}")
        elif isinstance(value , list):
            for index , item in enumerate(value):
                search(item , f"{path}[{index}]")
        elif value == target_value and type(value) == type(target_value):
            results.append({
                "Path" : path ,
                "Value" : value ,
                "Type" : type(value).__name__})
    search(data)
    return results