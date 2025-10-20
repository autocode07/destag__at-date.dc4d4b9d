from .api import AtDateParser


def parse(at_date_string):
    """TODO: Implement this function"""
    parser = AtDateParser()
    return parser.parse(at_date_string)


__all__ = ['AtDateParser', 'parse']
