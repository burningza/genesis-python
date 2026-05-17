import io
from docx import Document
from services.mandates.base import MandateGenerator
from services.mandates.factory import MandateFactory


class CryptoChecklistMandate(MandateGenerator):
    name = 'crypto_checklist'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(io.BytesIO(template_bytes))
        ind = kwargs.get('individual', {})
        h = MandateGenerator

        full_name = f"{ind.get('first_name', '')} {ind.get('last_name', '')}".strip().upper()

        h.set_checkbox_by_tag(doc, 'chkLoan_YES', kwargs.get('chkLoan_YES', False))
        h.set_checkbox_by_tag(doc, 'chkLoan_NO', kwargs.get('chkLoan_NO', True))
        h.set_checkbox_by_tag(doc, 'chkTOCLoan_YES', kwargs.get('chkTOCLoan_YES', False))
        h.set_checkbox_by_tag(doc, 'chkTOCLoan_NO', kwargs.get('chkTOCLoan_NO', True))
        h.set_checkbox_by_tag(doc, 'chkLoanInterest_YES', kwargs.get('chkLoanInterest_YES', False))
        h.set_checkbox_by_tag(doc, 'chkLoanInterest_NO', kwargs.get('chkLoanInterest_NO', True))
        h.set_checkbox_by_tag(doc, 'chkSDAFIA_YES', kwargs.get('chkSDAFIA_YES', False))
        h.set_checkbox_by_tag(doc, 'chkSDAFIA_NO', kwargs.get('chkSDAFIA_NO', True))

        h.set_plain_text_by_tag(doc, 'txtRelationship', kwargs.get('txtRelationship', ''))
        h.set_plain_text_by_tag(doc, 'ClientFullName', full_name or 'CLIENT NAME')
        h.set_plain_text_by_tag(doc, 'ClientIDNumber', ind.get('identification_number', ''))
        h.set_plain_text_by_tag(doc, 'ClientSignDate', kwargs.get('sign_date', ''))

        h.set_plain_text_by_tag(doc, 'PartnerKIFullName', kwargs.get('partner_ki_name', 'JACOBUS JOHANNES DE WET'))
        h.set_plain_text_by_tag(doc, 'PartnerKIIDNumber', kwargs.get('partner_ki_id', '80012305058080'))
        h.set_plain_text_by_tag(doc, 'PartnerKISignDate', kwargs.get('sign_date', ''))

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(CryptoChecklistMandate)