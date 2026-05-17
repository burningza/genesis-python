import io
from docx import Document
from services.mandates.base import MandateGenerator, MandateGenerator as h
from services.mandates.factory import MandateFactory


class CcmMandate(MandateGenerator):
    name = 'ccm'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(template_bytes)
        ind = kwargs.get('individual', {})
        addr = kwargs.get('address', {})
        bank = kwargs.get('bank_account', {})

        full_name = f"{ind.get('FirstName', '')} {ind.get('LastName', '')}".strip()
        home_addr = f"{addr.get('Line1', '')}, {addr.get('TownCity', '')}, {addr.get('CountryISO', 'ZA')}"

        h.set_plain_text_by_tag(doc, 'ClientFullname', full_name or 'Client Name')
        h.set_plain_text_by_tag(doc, 'ClientHomeAddress', home_addr)
        h.set_plain_text_by_tag(doc, 'CellphoneNumber', ind.get('MobileNumber', ''))
        h.set_plain_text_by_tag(doc, 'EmailAddress', ind.get('PublicEmail', ''))
        h.set_plain_text_by_tag(doc, 'IDNumber', ind.get('IdentificationNumber', ''))
        h.set_plain_text_by_tag(doc, 'TaxNumber', ind.get('TaxNumber', ''))
        h.set_plain_text_by_tag(doc, 'BankName', bank.get('BankName', '').upper())
        h.set_plain_text_by_tag(doc, 'BankAccountName', bank.get('AccountHolder', '').upper())
        h.set_plain_text_by_tag(doc, 'BankAccountNumber', bank.get('AccountNumber', ''))
        h.set_plain_text_by_tag(doc, 'BankBranchNumber', bank.get('BranchCode', ''))
        h.set_plain_text_by_tag(doc, 'SignedLocation', addr.get('TownCity', '').upper())

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(CcmMandate)
