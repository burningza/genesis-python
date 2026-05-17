from abc import ABC, abstractmethod
import os
from docx import Document
from docx.oxml.ns import qn


class MandateGenerator(ABC):
    """Base class for all mandate generators.
    Each mandate type subclasses this and implements populate().
    The factory dispatches by mandate name.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def generate(self, template_bytes: bytes, **kwargs) -> bytes:
        ...

    def get_template_path(self) -> str:
        """Return the absolute path to this mandate's docx template."""
        tmpl_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            'templates', 'docx'
        )
        name_map = {
            'ccm': 'ccm.docx',
            'appointment': 'appointment.docx',
            'fx_indemnity': 'fx_indemnity.docx',
            'crypto_checklist': 'crypto_checklist.docx',
            'individual_self_cert': 'individual_self_cert.docx',
            'entity_self_cert': 'entity_self_cert.docx',
        }
        filename = name_map.get(self.name, f'{self.name}.docx')
        return os.path.join(tmpl_dir, filename)

    @staticmethod
    def set_plain_text_by_tag(doc: Document, tag: str, text: str):
        for sdt in doc.element.body.iter(qn('w:sdt')):
            tag_elem = sdt.find(qn('w:sdtPr'))
            if tag_elem is not None:
                val = tag_elem.find(qn('w:tag'))
                if val is not None and val.get(qn('w:val')) == tag:
                    for r in sdt.iter(qn('w:r')):
                        t = r.find(qn('w:t'))
                        if t is not None:
                            t.text = text
                            return

    @staticmethod
    def set_checkbox_by_tag(doc: Document, tag: str, checked: bool):
        for sdt in doc.element.body.iter(qn('w:sdt')):
            tag_elem = sdt.find(qn('w:sdtPr'))
            if tag_elem is not None:
                val = tag_elem.find(qn('w:tag'))
                if val is not None and val.get(qn('w:val')) == tag:
                    # Toggle checked state
                    for checked_elem in sdt.iter(qn('w:checked')):
                        if checked:
                            checked_elem.set(qn('w:val'), '1')
                        else:
                            checked_elem.set(qn('w:val'), '0')
                        return
