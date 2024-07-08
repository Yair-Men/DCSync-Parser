# This file will run only when folder treated as a package/module (i.e. 'import dcsyncparser', or 'python -m dcysncparser')

# This method to be called only when importing to another script (To prevent execution when running as module from CLI [i.e. 'python -m dcysncparser'])
def run(**kwargs):
    """
    Iterating over kwargs from user, inserting to a list and parsing with argparse
    """

    from dcsyncparser.Helpers import arg_handler
    import argparse

    parser:argparse.ArgumentParser = arg_handler.__create_args()

    args_lst:list = []

    for k,v in kwargs.items():
        args_lst.append(f"--{k}")
        args_lst.append(v)

    args = parser.parse_args(args_lst)

    arg_handler.main(args=args)