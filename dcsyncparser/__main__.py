#/usr/bin/env python

# This file exists to support running as a moudle from CLI (i.e. python -m dcsyncparser)

print("Running __main__.py")


# Execute only when running from CLI as a moudle (i.e. python -m dcsyncparser ARGS)
if __name__ == "__main__":
    from dcsyncparser.Helpers import arg_handler
    arg_handler.main()

