import streamlit as st
import sys
from pathlib import Path
from utils.json_utils import (
    format_json , validate_json , minify_json , json_to_csv , csv_to_json ,
    find_json_paths , compare_json , escape_json , unescape_json , generate_json_schema ,
    analyze_json , sort_json , remove_json_key , rename_json_key , flatten_json , 
    unflatten_json , find_duplicate_json_keys , check_json_types , extract_json_arrays ,
    extract_json_objects , find_json_value)

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0 , str(ROOT_DIR))

def main():
    st.title("📋 JSON Formatter")
    st.write("Format, beautify and validate your JSON data.")
    st.divider()
    st.subheader("JSON Input")
    json_input = st.text_area(
        "Enter your JSON data:" ,
        height = 250 ,
        placeholder = '{"name":"CodeKit","version":1}')
    indent_size = st.selectbox(
        "Indentation Size" ,
        options = [2 , 4 , 8] ,
        index = 0)
    col1 , col2 = st.columns(2)
    with col1:
        format_button = st.button(
            "✨ Format JSON",
            use_container_width = True)
    with col2:
        validate_button = st.button(
            "✅ Validate JSON",
            use_container_width = True)
    if format_button:
        if not json_input.strip():
            st.warning("Please enter JSON data first.")
        else:
            try:
                formatted_json = format_json(json_input , indent = indent_size)
                st.success("JSON formatted successfully!")
                st.subheader("Formatted Output")
                st.code(formatted_json , language = "json")
            except ValueError as error:
                st.error(f"Invalid JSON: {error}")
    if validate_button:
        if not json_input.strip():
            st.warning("Please enter JSON data first.")
        else:
            is_valid , message = validate_json(json_input)
            if is_valid:
                st.success("Your JSON is valid! ✅")
                st.json(json_input)
            else:
                st.error("Your JSON is invalid! ❌")
                st.code(message , language = "text")

    st.divider()
    st.subheader("JSON Minifier")
    st.write("Remove unnecessary whitespace from your JSON data.")
    minify_button = st.button("⚡ Minify JSON" , use_container_width = True)
    if minify_button:
        if not json_input.strip():
            st.warning("Please enter JSON data first.")
        else:
            try:
                minified_json = minify_json(json_input)
                st.success("JSON minified successfully!")
                st.subheader("Minified Output")
                st.code(minified_json , language = "json")
            except ValueError as error:
                st.error(f"Invalid JSON: {error}")
    
    st.divider()
    st.subheader("JSON to CSV")
    json_csv_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '[{"name": "Ali", "age": 22}]' ,
        key = "json_csv_input")
    if st.button("Convert to CSV" , key = "convert_json_csv"):
        try:
            csv_output = json_to_csv(json_csv_input)
            st.success("JSON converted to CSV successfully!")
            st.code(csv_output , language = "csv")
            st.download_button(
                label = "Download CSV" ,
                data = csv_output.encode("utf-8-sig") ,
                file_name = "codekit_data.csv" ,
                mime = "text/csv")
        except (ValueError , TypeError) as error:
            st.error(f"Conversion Error: {error}")

    st.divider()
    st.subheader("CSV to JSON")
    csv_json_input = st.text_area(
        "Enter CSV data" ,
        height = 200 ,
        placeholder = "name,age,city\nAli,22,Tehran\nSara,25,Shiraz" ,
        key = "csv_json_input")
    if st.button("Convert to JSON" , key = "convert_csv_json"):
        try:
            json_output = csv_to_json(csv_json_input)
            st.success("CSV converted to JSON successfully!")
            st.code(json_output, language="json")
            st.download_button(
                label = "Download JSON" ,
                data = json_output.encode("utf-8-sig") ,
                file_name = "codekit_data.json" ,
                mime = "application/json")
        except (ValueError, TypeError) as error:
            st.error(f"Conversion Error: {error}")
    
    st.divider()
    st.subheader("JSON Path Finder")
    json_path_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"user": {"name": "Ali", "age": 22}}' ,
        key = "json_path_input")
    if st.button("Find JSON Paths" , key = "find_json_paths"):
        try:
            paths = find_json_paths(json_path_input)
            if paths:
                st.success(f"Found {len(paths)} JSON paths!")
                st.dataframe(
                    paths ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.info("No values found in JSON.")
        except (ValueError , TypeError) as error:
            st.error(f"Error: {error}")

    st.divider()
    st.subheader("JSON Diff Checker")
    col1 , col2 = st.columns(2)
    with col1:
        json1_input = st.text_area(
            "First JSON" ,
            height = 250 ,
            placeholder = '{"name": "Ali", "age": 22}' ,
            key = "json_diff_first")
    with col2:
        json2_input = st.text_area(
            "Second JSON" ,
            height = 250 ,
            placeholder = '{"name": "Ali", "age": 25}' ,
            key = "json_diff_second")
    if st.button("Compare JSON" , key = "compare_json_button"):
        try:
            differences = compare_json(
                json1_input ,
                json2_input)
            if differences:
                st.warning(f"Found {len(differences)} differences!")
                st.dataframe(
                    differences ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.success("Both JSON documents are identical!")
        except (ValueError , TypeError) as error:
            st.error(f"Comparison Error: {error}")
    
    st.divider()
    st.subheader("JSON Escape / Unescape")
    escape_input = st.text_area(
        "Enter JSON or text to Escape" ,
        height = 150 ,
        placeholder = '{"name": "Ali", "city": "Tehran"}' ,
        key = "escape_input")
    if st.button("Escape JSON" , key = "escape_json_button"):
        try:
            escaped_output = escape_json(escape_input)
            st.success("Text escaped successfully!")
            st.code(escaped_output , language = "text")
        except (ValueError, TypeError) as error:
            st.error(f"Escape Error: {error}")

    st.divider()
    unescape_input = st.text_area(
        "Enter escaped JSON string to Unescape" ,
        height = 150 ,
        placeholder = '"{\\"name\\": \\"Ali\\", \\"city\\": \\"Tehran\\"}"' ,
        key = "unescape_input")
    if st.button("Unescape JSON" , key = "unescape_json_button"):
        try:
            unescaped_output = unescape_json(unescape_input)
            st.success("Text unescaped successfully!")
            st.code(unescaped_output , language = "text")
        except (ValueError , TypeError) as error:
            st.error(f"Unescape Error: {error}")
    
    st.divider()
    st.subheader("JSON Schema Generator")
    schema_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "age": 22, "active": true}' ,
        key = "schema_input")
    if st.button("Generate JSON Schema" , key = "generate_schema_button"):
        try:
            schema_output = generate_json_schema(schema_input)
            st.success("JSON Schema generated successfully!")
            st.code(schema_output, language = "json")
            st.download_button(
                label = "Download JSON Schema" ,
                data = schema_output.encode("utf-8-sig") ,
                file_name = "codekit_schema.json" ,
                mime = "application/json")
        except (ValueError , TypeError) as error:
            st.error(f"Schema Generation Error: {error}")

    st.divider()
    st.subheader("JSON Data Statistics")
    stats_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "age": 22, "active": true}' ,
        key = "stats_input")
    if st.button("Analyze JSON" , key = "analyze_json_button"):
        try:
            stats = analyze_json(stats_input)
            st.success("JSON analysis completed successfully!")
            col1 , col2 , col3 , col4 = st.columns(4)
            with col1:
                st.metric("Objects" , stats["Objects"])
            with col2:
                st.metric("Arrays" , stats["Arrays"])
            with col3:
                st.metric("Keys" , stats["Keys"])
            with col4:
                st.metric("Total Values" , stats["Total Values"])
            col5 , col6 , col7 , col8 = st.columns(4)    
            with col5:
                st.metric("Strings" , stats["Strings"])
            with col6:
                st.metric("Numbers" , stats["Numbers"])
            with col7:
                st.metric("Booleans" , stats["Booleans"])
            with col8:
                st.metric("Nulls" , stats["Nulls"])
                st.metric("Maximum Depth", stats["Max Depth"])
        except (ValueError, TypeError) as error:
            st.error(f"Analysis Error: {error}")
    
    st.divider()
    st.subheader("JSON Sorter")
    sort_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"zebra": 1, "apple": 2, "user": {"name": "Ali"}}' ,
        key = "sort_input")
    if st.button("Sort JSON" , key = "sort_json_button"):
        try:
            sorted_output = sort_json(sort_input)
            st.success("JSON keys sorted successfully!")
            st.code(sorted_output , language = "json")
            st.download_button(
                label = "Download Sorted JSON" ,
                data = sorted_output.encode("utf-8-sig") ,
                file_name = "codekit_sorted.json" ,
                mime = "application/json")
        except (ValueError , TypeError) as error:
            st.error(f"Sorting Error: {error}")
    
    st.divider()
    st.subheader("JSON Key Remover")
    key_remove_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "password": "12345"}' ,
        key = "key_remove_input")
    key_to_remove = st.text_input(
        "Enter key to remove" ,
        placeholder = "e.g. password" ,
        key = "key_to_remove")
    if st.button("Remove JSON Key" , key = "remove_json_key_button"):
        try:
            if not key_remove_input.strip():
                st.error("Please enter JSON data.")
            elif not key_to_remove.strip():
                st.error("Please enter a key to remove.")
            else:
                cleaned_json = remove_json_key(
                    key_remove_input ,
                    key_to_remove)
                st.success("JSON key removed successfully!")
                st.code(cleaned_json , language="json")
                st.download_button(
                    label = "Download Cleaned JSON" ,
                    data = cleaned_json.encode("utf-8-sig") ,
                    file_name = "codekit_cleaned.json" ,
                    mime = "application/json")
        except (ValueError, TypeError) as error:
            st.error(f"Key Removal Error: {error}")

    st.divider()
    st.subheader("JSON Key Renamer")
    rename_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"first_name": "Ali", "age": 22}' ,
        key = "rename_input")
    col1 , col2 = st.columns(2)
    with col1:
        old_key = st.text_input(
            "Old Key" ,
            placeholder = "first_name" ,
            key = "old_key")
    with col2:
        new_key = st.text_input(
            "New Key" ,
            placeholder = "username" ,
            key = "new_key")
    if st.button("Rename JSON Key" , key = "rename_json_key_button"):
        try:
            if not rename_input.strip():
                st.error("Please enter JSON data.")
            elif not old_key.strip() or not new_key.strip():
                st.error("Please enter both old and new keys.")
            else:
                renamed_json = rename_json_key(
                    rename_input ,
                    old_key ,
                    new_key)
                st.success("JSON key renamed successfully!")
                st.code(renamed_json , language="json")  
                st.download_button(
                    label = "Download Renamed JSON" ,
                    data = renamed_json.encode("utf-8-sig") ,
                    file_name = "codekit_renamed.json" ,
                    mime = "application/json")
        except (ValueError , TypeError) as error:
            st.error(f"Key Renaming Error: {error}")

    st.divider()
    st.subheader("JSON Flatten")
    flatten_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"user": {"name": "Ali", "age": 22}}' ,
        key = "flatten_input")
    if st.button("Flatten JSON" , key = "flatten_json_button"):
        try:
            flattened_output = flatten_json(flatten_input)
            st.success("JSON flattened successfully!")
            st.code(flattened_output , language = "json")
            st.download_button(
                label = "Download Flattened JSON" ,
                data = flattened_output.encode("utf-8-sig") ,
                file_name = "codekit_flattened.json" ,
                mime = "application/json")
        except (ValueError , TypeError) as error:
            st.error(f"Flattening Error: {error}")

    st.divider()
    st.subheader("JSON Unflatten")
    unflatten_input = st.text_area(
        "Enter Flattened JSON data" ,
        height = 200 ,
        placeholder = '{"user.name": "Ali", "user.age": 22}' ,
        key = "unflatten_input")
    if st.button("Unflatten JSON" , key = "unflatten_json_button"):
        try:
            unflattened_output = unflatten_json(unflatten_input)
            st.success("JSON unflattened successfully!")
            st.code(unflattened_output, language="json")
            st.download_button(
                label = "Download Unflattened JSON" ,
                data = unflattened_output.encode("utf-8-sig") ,
                file_name = "codekit_unflattened.json" ,
                mime = "application/json")
        except (ValueError , TypeError) as error:
            st.error(f"Unflattening Error: {error}")
    
    st.divider()
    st.subheader("JSON Duplicate Key Checker")
    duplicate_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "age": 22}' ,
        key = "duplicate_input")
    if st.button("Check Duplicate Keys" , key = "check_duplicate_keys_button"):
        try:
            duplicates = find_duplicate_json_keys(duplicate_input)
            if duplicates:
                st.warning(f"Found {len(duplicates)} duplicate key(s)!")
                st.write(duplicates)
            else:
                st.success("No duplicate keys found!")
        except (ValueError, TypeError) as error:
            st.error(f"JSON Error: {error}")
    
    st.divider()
    st.subheader("JSON Type Checker")
    type_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "age": 22}' ,
        key = "type_checker_input")
    if st.button("Check JSON Types" , key = "check_json_types_button"):
        try:
            results = check_json_types(type_input)
            if results:
                st.success(f"Successfully detected {len(results)} JSON elements!")
                st.dataframe(
                    results ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.info("No JSON elements found.")
        except (ValueError , TypeError) as error:
            st.error(f"JSON Error: {error}")

    st.divider()
    st.subheader("JSON Array Extractor")
    array_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"skills": ["Python", "SQL"]}' ,
        key = "array_extractor_input")
    if st.button("Extract JSON Arrays" , key = "extract_json_arrays_button"):
        try:
            arrays = extract_json_arrays(array_input)
            if arrays:
                st.success(f"Found {len(arrays)} array(s)!")
                st.dataframe(
                    arrays ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.info("No arrays found in the JSON data.")
        except (ValueError , TypeError) as error:
            st.error(f"JSON Error: {error}")
    
    st.divider()
    st.subheader("JSON Object Extractor")
    object_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "profile": {"city": "Amsterdam"}}' ,
        key = "object_extractor_input")
    if st.button("Extract JSON Objects" , key = "extract_json_objects_button"):
        try:
            objects = extract_json_objects(object_input)
            if objects:
                st.success(f"Found {len(objects)} JSON object(s)!")
                st.dataframe(
                    objects ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.info("No JSON objects found.")
        except (ValueError , TypeError) as error:
            st.error(f"JSON Error: {error}")

    st.divider()
    st.subheader("JSON Value Finder")
    value_input = st.text_area(
        "Enter JSON data" ,
        height = 200 ,
        placeholder = '{"name": "Ali", "skills": ["Python", "SQL"]}' ,
        key = "value_finder_input")
    target_value = st.text_input(
        "Enter value to search" ,
        placeholder = "Python" ,
        key = "target_value_input")
    if st.button("Find JSON Value" , key="find_json_value_button"):
        try:
            results = find_json_value(value_input, target_value)
            if results:
                st.success(f"Found {len(results)} matching value(s)!")
                st.dataframe(
                    results ,
                    use_container_width = True ,
                    hide_index = True)
            else:
                st.info("No matching values found.")
        except (ValueError , TypeError) as error:
            st.error(f"JSON Error: {error}")
            
if __name__ == "__main__":
    main()
