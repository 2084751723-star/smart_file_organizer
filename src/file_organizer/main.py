from file_organizer.organizer import Cli

def main():
    cli=Cli()
    cli.print_main_menu()
    cli.set_source_dir()
    cli.set_destination_dir()
    cli.create_organizer()
    cli.print_main_menu2()
    cli.copy_files()

if __name__=="__main__":
    main()