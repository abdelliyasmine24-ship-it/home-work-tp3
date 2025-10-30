# ISP - Interface Segregation Principle

class Printable:
    def print_document(self, doc):
        pass


class Scannable:
    def scan_document(self, doc):
        pass


class Faxable:
    def fax_document(self, doc):
        pass


class BasicPrinter(Printable):
    def print_document(self, doc):
        print('Printing', doc)


class AdvancedPrinter(Printable, Scannable, Faxable):
    def print_document(self, doc):
        print('Printing', doc)

    def scan_document(self, doc):
        print('Scanning', doc)

    def fax_document(self, doc):
        print('Faxing', doc)


if __name__ == '__main__':
    BasicPrinter().print_document('file.pdf')
    AdvancedPrinter().scan_document('file.pdf')

