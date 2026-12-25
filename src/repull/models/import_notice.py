from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_notice_code import ImportNoticeCode
from typing import cast

if TYPE_CHECKING:
  from ..models.import_notice_imports_item import ImportNoticeImportsItem





T = TypeVar("T", bound="ImportNotice")



@_attrs_define
class ImportNotice:
    """ Added to the body of every data read (reservations, conversations and messages, listings and properties, calendar,
    transactions and payouts, reviews, guests, inquiries, summaries — unified and per channel) while an import of a
    connected account in scope is still running: the first import after connecting, a room mapping or a reconnect.
    Lists, totals and counts in that response are not final — an item not imported yet is missing, not absent. A per-
    channel read is in scope of that channel's imports, and `?account_id=` narrows it to that account. The same
    response's `dataFreshness` says `reason: "importing"`. It disappears once the import completes (the
    `account.import.completed` webhook) or fails. Tell the user the import is still running; never present missing items
    as empty or totals as final.

        Attributes:
            code (ImportNoticeCode):
            counts_final (bool): Always `false`: lists, totals and counts in this response can still grow.
            message (str):  Example: An import is still running for Airbnb account 477790856 (started 17 minutes ago;
                listings, reservations, conversations still importing). Lists, totals and counts in this response are not final:
                items that have not been imported yet are missing, not absent. Read again once the import completes..
            fix (str):  Example: Follow it on GET /v1/connections/airbnb:477790856/imports or wait for the
                account.import.completed webhook, then read again. Most accounts finish in 5 to 15 minutes; accounts with
                hundreds of listings can take an hour or more..
            docs_url (str):  Example: https://repull.dev/docs/imports.
            imports (list[ImportNoticeImportsItem]): The running imports in scope of this request.
     """

    code: ImportNoticeCode
    counts_final: bool
    message: str
    fix: str
    docs_url: str
    imports: list[ImportNoticeImportsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice_imports_item import ImportNoticeImportsItem
        code = self.code.value

        counts_final = self.counts_final

        message = self.message

        fix = self.fix

        docs_url = self.docs_url

        imports = []
        for imports_item_data in self.imports:
            imports_item = imports_item_data.to_dict()
            imports.append(imports_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "countsFinal": counts_final,
            "message": message,
            "fix": fix,
            "docsUrl": docs_url,
            "imports": imports,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice_imports_item import ImportNoticeImportsItem
        d = dict(src_dict)
        code = ImportNoticeCode(d.pop("code"))




        counts_final = d.pop("countsFinal")

        message = d.pop("message")

        fix = d.pop("fix")

        docs_url = d.pop("docsUrl")

        imports = []
        _imports = d.pop("imports")
        for imports_item_data in (_imports):
            imports_item = ImportNoticeImportsItem.from_dict(imports_item_data)



            imports.append(imports_item)


        import_notice = cls(
            code=code,
            counts_final=counts_final,
            message=message,
            fix=fix,
            docs_url=docs_url,
            imports=imports,
        )


        import_notice.additional_properties = d
        return import_notice

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
