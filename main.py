import sys
import subprocess

def main():
    """
   ain execution entry point for the AI Delivery Optimizer System.
    Automatically launches the Streamlit User Interface.
    """ 
    print("Starting AI Delivery Optimizer UI...")
    print("If this fails, ensure you have installed the requirements:")
    print("pip install -r requirements.txt\n")
    
    try:
        # Run streamlit as a subprocess using the current python executable
        subprocess.run([sys.executable, "-m", "streamlit", "run", "ui.py"], check=True)
    except KeyboardInterrupt:
        print("\nExiting application...")
    except Exception as e:
        print(f"Error launching Streamlit UI. Details:\n{e}")

if __name__ == "__main__":
    main()
