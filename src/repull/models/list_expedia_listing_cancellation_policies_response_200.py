from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_notice import ImportNotice
  from ..models.list_expedia_listing_cancellation_policies_response_200_data import ListExpediaListingCancellationPoliciesResponse200Data
  from ..models.list_expedia_listing_cancellation_policies_response_200_expedia import ListExpediaListingCancellationPoliciesResponse200Expedia





T = TypeVar("T", bound="ListExpediaListingCancellationPoliciesResponse200")



@_attrs_define
class ListExpediaListingCancellationPoliciesResponse200:
    """ 
        Attributes:
            data (ListExpediaListingCancellationPoliciesResponse200Data | Unset):
            expedia (ListExpediaListingCancellationPoliciesResponse200Expedia | Unset): The Expedia property and room type
                the listing is a unit of.
            job_id (str | Unset): The Partner Central job that answered.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: ListExpediaListingCancellationPoliciesResponse200Data | Unset = UNSET
    expedia: ListExpediaListingCancellationPoliciesResponse200Expedia | Unset = UNSET
    job_id: str | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice import ImportNotice
        from ..models.list_expedia_listing_cancellation_policies_response_200_data import ListExpediaListingCancellationPoliciesResponse200Data
        from ..models.list_expedia_listing_cancellation_policies_response_200_expedia import ListExpediaListingCancellationPoliciesResponse200Expedia
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

        job_id = self.job_id

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice import ImportNotice
        from ..models.list_expedia_listing_cancellation_policies_response_200_data import ListExpediaListingCancellationPoliciesResponse200Data
        from ..models.list_expedia_listing_cancellation_policies_response_200_expedia import ListExpediaListingCancellationPoliciesResponse200Expedia
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: ListExpediaListingCancellationPoliciesResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = ListExpediaListingCancellationPoliciesResponse200Data.from_dict(_data)




        _expedia = d.pop("expedia", UNSET)
        expedia: ListExpediaListingCancellationPoliciesResponse200Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = ListExpediaListingCancellationPoliciesResponse200Expedia.from_dict(_expedia)




        job_id = d.pop("jobId", UNSET)

        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        list_expedia_listing_cancellation_policies_response_200 = cls(
            data=data,
            expedia=expedia,
            job_id=job_id,
            import_notice=import_notice,
        )


        list_expedia_listing_cancellation_policies_response_200.additional_properties = d
        return list_expedia_listing_cancellation_policies_response_200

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
