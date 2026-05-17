import io
from docx import Document
from services.mandates.base import MandateGenerator
from services.mandates.factory import MandateFactory


class FxIndemnityMandate(MandateGenerator):
    name = 'fx_indemnity'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(io.BytesIO(template_bytes))
        ind = kwargs.get('individual', {})
        h = MandateGenerator

        full_name = f"{ind.get('first_name', '')} {ind.get('middle_names', '')} {ind.get('last_name', '')}".strip().upper()

        h.set_plain_text_by_tag(doc, 'ClientFullname', full_name or 'CLIENT NAME')
        h.set_plain_text_by_tag(doc, 'ClientIDNumber', ind.get('identification_number', ''))

        # Checkboxes (SDA, FIA-SDA, FIA-TCC)
        h.set_checkbox_by_tag(doc, 'chkSDA', kwargs.get('chkSDA', False))
        h.set_plain_text_by_tag(doc, 'SDACurrencyamount', kwargs.get('SDACurrencyAmount', ''))
        h.set_plain_text_by_tag(doc, 'SDARandAmount', kwargs.get('SDARandAmount', ''))

        h.set_checkbox_by_tag(doc, 'chkFIA_SDA', kwargs.get('chkFIA_SDA', False))
        h.set_plain_text_by_tag(doc, 'FIA-SDA-RandAmount', kwargs.get('FIA_SDA_RandAmount', ''))
        h.set_plain_text_by_tag(doc, 'FIA-SDA-CurrencyAmount', kwargs.get('FIA_SDA_CurrencyAmount', ''))

        h.set_checkbox_by_tag(doc, 'chkFIA_TCC', kwargs.get('chkFIA_TCC', False))
        h.set_plain_text_by_tag(doc, 'FIA-TCC-RandAmount', kwargs.get('FIA_TCC_RandAmount', ''))
        h.set_plain_text_by_tag(doc, 'FIA-TCC-CurrencyAmount', kwargs.get('FIATaxCert_CurrencyAmount', ''))

        h.set_plain_text_by_tag(doc, 'SignDate', kwargs.get('sign_date', ''))

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(FxIndemnityMandate)