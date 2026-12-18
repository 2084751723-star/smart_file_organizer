from file_organizer.cli import Cli
from file_organizer.logger import setup_logging
def main():
    setup_logging()
    cli=Cli()
    cli.print_main_menu()
    cli.set_source_dir()
    cli.set_destination_dir()
    cli.create_organizer()
    cli.print_main_menu2()
    cli.copy_files()

if __name__=="__main__":
    main()