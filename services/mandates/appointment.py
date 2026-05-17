import io
from docx import Document
from services.mandates.base import MandateGenerator, MandateGenerator as h
from services.mandates.factory import MandateFactory


class AppointmentMandate(MandateGenerator):
    name = 'appointment'

    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        doc = Document(template_bytes)
        ind = kwargs.get('individual', {})

        full_name = f"{ind.get('FirstName', '')} {ind.get('LastName', '')}".strip()
        id_num = ind.get('IdentificationNumber', '')

        h.set_plain_text_by_tag(doc, 'UndersignedFullname', full_name or 'Full Name')
        h.set_plain_text_by_tag(doc, 'UndersignedIDNumber', id_num)
        h.set_plain_text_by_tag(doc, 'PartnerName1', kwargs.get('partner_name', 'Partner Name'))
        h.set_plain_text_by_tag(doc, 'PartnerRegistrationNumber', kwargs.get('regno', ''))
        h.set_plain_text_by_tag(doc, 'PartnerKeyIndividual', kwargs.get('ki_name', ''))
        h.set_plain_text_by_tag(doc, 'ClientSignatureName', full_name)
        h.set_plain_text_by_tag(doc, 'PartnerSignatureDate', kwargs.get('signature_date', ''))

        buf = io.BytesIO()
        doc.save(buf)
        return buf.getvalue()


MandateFactory.register(AppointmentMandate)
