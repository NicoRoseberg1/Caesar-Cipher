

import time
import os

def encrypt(text, shift):
   
    result = ""
    
    for char in text:
        # Check if character is an uppercase letter
        if char.isupper():
            # Shift uppercase letter
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        # Check if character is a lowercase letter
        elif char.islower():
            # Shift lowercase letter
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            # Keep non-alphabetic characters as is
            result += char
    
    return result


def decrypt(text, shift):
    
    # Decryption is just encryption with negative shift
    return encrypt(text, -shift)


def get_valid_shift():
    
    while True:
        try:
            shift = int(input("Enter shift value (integer): "))
            return shift
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def get_valid_choice(prompt, options):
    
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        print(f"Invalid choice! Please enter one of: {', '.join(options)}")


def display_statistics(original, processed, operation):
    
    print("\n" + "=" * 50)
    print(f"    {operation.upper()} STATISTICS")
    print("=" * 50)
    print(f"Original length: {len(original):,} characters")
    print(f"Processed length: {len(processed):,} characters")
    print(f"Number of letters processed: {sum(1 for c in original if c.isalpha()):,}")
    print(f"Number of non-letters preserved: {sum(1 for c in original if not c.isalpha()):,}")
    
    # Calculate compression/expansion (should be 0 for Caesar Cipher)
    diff = len(processed) - len(original)
    if diff == 0:
        print("Size unchanged: No compression or expansion")
    elif diff > 0:
        print(f"Size increased by: {diff} characters")
    else:
        print(f"Size decreased by: {abs(diff)} characters")


def process_file():
    
    print("\n" + "=" * 50)
    print("    FILE PROCESSING")
    print("=" * 50)
    
    filename = input("Enter filename (with .txt extension): ").strip()
    
    try:
        # Check if file exists
        if not os.path.exists(filename):
            print(f"Error: File '{filename}' not found!")
            return
        
        # Get file size
        file_size = os.path.getsize(filename)
        print(f"File size: {file_size:,} bytes")
        
        # Read file
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        if not content:
            print("File is empty!")
            return
        
        print(f"\nFile loaded successfully!")
        print(f"Content length: {len(content):,} characters")
        print(f"Preview: {content[:200]}...")
        
        # Choose operation
        print("\nWhat would you like to do?")
        print("1. Encrypt the file")
        print("2. Decrypt the file")
        choice = get_valid_choice("Choose (1-2): ", ['1', '2'])
        
        shift = get_valid_shift()
        
        start_time = time.time()
        
        if choice == '1':
            result = encrypt(content, shift)
            operation = "Encryption"
        else:
            result = decrypt(content, shift)
            operation = "Decryption"
        
        end_time = time.time()
        
        # Display statistics
        display_statistics(content, result, operation)
        
        # Save to new file
        output_filename = f"{operation.lower()}_{filename}"
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(result)
        
        print(f"\n✓ {operation} complete!")
        print(f"✓ Result saved to: {output_filename}")
        print(f"✓ Processing time: {end_time - start_time:.4f} seconds")
        
        # Show preview
        print(f"\nPreview of {operation.lower()}ed text:")
        print("-" * 50)
        print(result[:500])
        if len(result) > 500:
            print("... (truncated)")
        
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'!")
    except UnicodeDecodeError:
        print(f"Error: File '{filename}' is not a text file!")
    except Exception as e:
        print(f"Unexpected error: {e}")


def brute_force_decrypt(text):
    
    print("\n" + "=" * 50)
    print("    BRUTE FORCE DECRYPTION (All 26 Shifts)")
    print("=" * 50)
    
    results = {}
    for shift in range(26):
        decrypted = decrypt(text, shift)
        results[shift] = decrypted
        # Show only the first few characters for each shift
        preview = decrypted[:100] + "..." if len(decrypted) > 100 else decrypted
        print(f"Shift {shift:2d}: {preview}")
    
    return results


def performance_test():
    
    print("\n" + "=" * 60)
    print("    PERFORMANCE TEST")
    print("=" * 60)
    
    # Test text sizes
    test_sizes = [100, 1000, 10000, 100000]
    base_text = "The quick brown fox jumps over the lazy dog. " * 100
    
    print(f"{'Size':<12} {'Encryption':<15} {'Decryption':<15} {'Status':<10}")
    print("-" * 55)
    
    for size in test_sizes:
        # Create text of exact size
        text = base_text[:size]
        shift = 5
        
        # Test encryption
        start = time.time()
        encrypted = encrypt(text, shift)
        enc_time = time.time() - start
        
        # Test decryption
        start = time.time()
        decrypted = decrypt(encrypted, shift)
        dec_time = time.time() - start
        
        # Verify
        is_correct = text == decrypted
        status = "✓" if is_correct else "✗"
        
        print(f"{size:<12,} {enc_time:<15.4f} {dec_time:<15.4f} {status:<10}")
        
        if not is_correct:
            print(f"  Error: Decryption failed for size {size}")


def interactive_mode():
    
    print("\n" + "=" * 50)
    print("    INTERACTIVE MODE")
    print("=" * 50)
    
    while True:
        print("\n" + "-" * 40)
        print("What would you like to do?")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Encrypt/Decrypt from file")
        print("4. Brute force decrypt (try all shifts)")
        print("5. Performance test")
        print("6. Exit")
        
        choice = get_valid_choice("\nEnter your choice (1-6): ", ['1', '2', '3', '4', '5', '6'])
        
        if choice == '1':
            # Encryption
            message = input("Enter the message to encrypt: ")
            if not message:
                print("Empty message!")
                continue
            shift = get_valid_shift()
            
            start_time = time.time()
            encrypted = encrypt(message, shift)
            end_time = time.time()
            
            print(f"\n✓ Encryption completed in {end_time - start_time:.4f} seconds")
            display_statistics(message, encrypted, "Encryption")
            print(f"\nOriginal message: {message}")
            print(f"Encrypted message: {encrypted}")
            print(f"Shift used: {shift}")
            
        elif choice == '2':
            # Decryption
            message = input("Enter the message to decrypt: ")
            if not message:
                print("Empty message!")
                continue
            shift = get_valid_shift()
            
            start_time = time.time()
            decrypted = decrypt(message, shift)
            end_time = time.time()
            
            print(f"\n✓ Decryption completed in {end_time - start_time:.4f} seconds")
            display_statistics(message, decrypted, "Decryption")
            print(f"\nEncrypted message: {message}")
            print(f"Decrypted message: {decrypted}")
            print(f"Shift used: {shift}")
            
        elif choice == '3':
            # File processing
            process_file()
            
        elif choice == '4':
            # Brute force
            message = input("Enter the encrypted message to brute force: ")
            if not message:
                print("Empty message!")
                continue
            brute_force_decrypt(message)
            
            # Ask if user wants to save results
            save = input("\nSave results to file? (y/n): ").strip().lower()
            if save == 'y':
                filename = input("Enter filename (with .txt extension): ")
                try:
                    with open(filename, 'w', encoding='utf-8') as file:
                        file.write(f"Brute Force Results\n")
                        file.write("=" * 50 + "\n\n")
                        for shift in range(26):
                            decrypted = decrypt(message, shift)
                            file.write(f"Shift {shift}: {decrypted}\n")
                    print(f"Results saved to: {filename}")
                except Exception as e:
                    print(f"Error saving file: {e}")
            
        elif choice == '5':
            # Performance test
            performance_test()
            
        elif choice == '6':
            print("\nThank you for using the Caesar Cipher program!")
            break


def demonstrate():
    
    print("\n" + "=" * 50)
    print("    DEMONSTRATION")
    print("=" * 50)
    
    # Example 1: Basic encryption
    print("\nExample 1: Basic Encryption")
    print("-" * 40)
    message = "Hello, World!"
    shift = 3
    encrypted = encrypt(message, shift)
    decrypted = decrypt(encrypted, shift)
    
    print(f"Original:  {message}")
    print(f"Shift:     {shift}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Success:   {message == decrypted}")
    
    # Example 2: Different shift value
    print("\nExample 2: Different Shift")
    print("-" * 40)
    message = "Python Programming"
    shift = 5
    encrypted = encrypt(message, shift)
    decrypted = decrypt(encrypted, shift)
    
    print(f"Original:  {message}")
    print(f"Shift:     {shift}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Success:   {message == decrypted}")
    
    # Example 3: Large text
    print("\nExample 3: Large Text")
    print("-" * 40)
    large_text = """The Caesar cipher is one of the simplest and most widely known 
encryption techniques. It is a type of substitution cipher in which each 
letter in the plaintext is replaced by a letter some fixed number of 
positions down the alphabet. For example, with a shift of 3, A would be 
replaced by D, B would become E, and so on."""
    
    shift = 3
    start_time = time.time()
    encrypted_large = encrypt(large_text, shift)
    enc_time = time.time() - start_time
    
    start_time = time.time()
    decrypted_large = decrypt(encrypted_large, shift)
    dec_time = time.time() - start_time
    
    print(f"Original length: {len(large_text):,} characters")
    print(f"Shift: {shift}")
    print(f"Encryption time: {enc_time:.4f} seconds")
    print(f"Decryption time: {dec_time:.4f} seconds")
    print(f"Successfully decrypted: {large_text == decrypted_large}")
    print(f"\nPreview of encrypted text:")
    print(encrypted_large[:150] + "..." if len(encrypted_large) > 150 else encrypted_large)
    
    # Example 4: Edge cases
    print("\nExample 4: Edge Cases")
    print("-" * 40)
    test_cases = [
        ("No shift", 0),
        ("ALL UPPERCASE", 5),
        ("123 numbers!", 3),
        ("Special @#$% chars", 7),
    ]
    
    for text, shift in test_cases:
        encrypted = encrypt(text, shift)
        decrypted = decrypt(encrypted, shift)
        status = "✓" if text == decrypted else "✗"
        print(f"'{text[:20]}' -> Shift {shift}: {status}")


def main():
    
    print("=" * 60)
    print("    CAESAR CIPHER IMPLEMENTATION")
    print("    Task-01: Encrypt and Decrypt Text")
    print("=" * 60)
    
    # Run demonstration
    demonstrate()
    
    # Ask user to continue to interactive mode
    print("\n" + "=" * 60)
    cont = input("\nContinue to interactive mode? (y/n): ").strip().lower()
    if cont == 'y':
        interactive_mode()
    else:
        print("\nThank you for using the Caesar Cipher program!")
        print("Run the program again to use interactive mode.")

if __name__ == "__main__":
    main()