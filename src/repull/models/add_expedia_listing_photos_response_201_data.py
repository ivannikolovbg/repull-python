from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_expedia_listing_photos_response_201_data_added_item import AddExpediaListingPhotosResponse201DataAddedItem
  from ..models.add_expedia_listing_photos_response_201_data_failed_item import AddExpediaListingPhotosResponse201DataFailedItem
  from ..models.add_expedia_listing_photos_response_201_data_replace_errors_item import AddExpediaListingPhotosResponse201DataReplaceErrorsItem
  from ..models.add_expedia_listing_photos_response_201_data_replaced_item import AddExpediaListingPhotosResponse201DataReplacedItem
  from ..models.add_expedia_listing_photos_response_201_data_skipped_item import AddExpediaListingPhotosResponse201DataSkippedItem





T = TypeVar("T", bound="AddExpediaListingPhotosResponse201Data")



@_attrs_define
class AddExpediaListingPhotosResponse201Data:
    """ 
        Attributes:
            added (list[AddExpediaListingPhotosResponse201DataAddedItem]):
            failed (list[AddExpediaListingPhotosResponse201DataFailedItem]):
            skipped (list[AddExpediaListingPhotosResponse201DataSkippedItem] | Unset): Present when reported: photos Expedia
                already held at the same URL, not added twice.
            replaced (list[AddExpediaListingPhotosResponse201DataReplacedItem] | Unset): Present when reported: an older
                copy of the same photo swapped for the new one (rooms, label and cover carried over, the old copy deleted).
            replace_errors (list[AddExpediaListingPhotosResponse201DataReplaceErrorsItem] | Unset): Present when reported: a
                swap that did not complete; the old copies were kept.
     """

    added: list[AddExpediaListingPhotosResponse201DataAddedItem]
    failed: list[AddExpediaListingPhotosResponse201DataFailedItem]
    skipped: list[AddExpediaListingPhotosResponse201DataSkippedItem] | Unset = UNSET
    replaced: list[AddExpediaListingPhotosResponse201DataReplacedItem] | Unset = UNSET
    replace_errors: list[AddExpediaListingPhotosResponse201DataReplaceErrorsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_expedia_listing_photos_response_201_data_added_item import AddExpediaListingPhotosResponse201DataAddedItem
        from ..models.add_expedia_listing_photos_response_201_data_failed_item import AddExpediaListingPhotosResponse201DataFailedItem
        from ..models.add_expedia_listing_photos_response_201_data_replace_errors_item import AddExpediaListingPhotosResponse201DataReplaceErrorsItem
        from ..models.add_expedia_listing_photos_response_201_data_replaced_item import AddExpediaListingPhotosResponse201DataReplacedItem
        from ..models.add_expedia_listing_photos_response_201_data_skipped_item import AddExpediaListingPhotosResponse201DataSkippedItem
        added = []
        for added_item_data in self.added:
            added_item = added_item_data.to_dict()
            added.append(added_item)



        failed = []
        for failed_item_data in self.failed:
            failed_item = failed_item_data.to_dict()
            failed.append(failed_item)



        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)



        replaced: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.replaced, Unset):
            replaced = []
            for replaced_item_data in self.replaced:
                replaced_item = replaced_item_data.to_dict()
                replaced.append(replaced_item)



        replace_errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.replace_errors, Unset):
            replace_errors = []
            for replace_errors_item_data in self.replace_errors:
                replace_errors_item = replace_errors_item_data.to_dict()
                replace_errors.append(replace_errors_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "added": added,
            "failed": failed,
        })
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if replaced is not UNSET:
            field_dict["replaced"] = replaced
        if replace_errors is not UNSET:
            field_dict["replaceErrors"] = replace_errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_expedia_listing_photos_response_201_data_added_item import AddExpediaListingPhotosResponse201DataAddedItem
        from ..models.add_expedia_listing_photos_response_201_data_failed_item import AddExpediaListingPhotosResponse201DataFailedItem
        from ..models.add_expedia_listing_photos_response_201_data_replace_errors_item import AddExpediaListingPhotosResponse201DataReplaceErrorsItem
        from ..models.add_expedia_listing_photos_response_201_data_replaced_item import AddExpediaListingPhotosResponse201DataReplacedItem
        from ..models.add_expedia_listing_photos_response_201_data_skipped_item import AddExpediaListingPhotosResponse201DataSkippedItem
        d = dict(src_dict)
        added = []
        _added = d.pop("added")
        for added_item_data in (_added):
            added_item = AddExpediaListingPhotosResponse201DataAddedItem.from_dict(added_item_data)



            added.append(added_item)


        failed = []
        _failed = d.pop("failed")
        for failed_item_data in (_failed):
            failed_item = AddExpediaListingPhotosResponse201DataFailedItem.from_dict(failed_item_data)



            failed.append(failed_item)


        _skipped = d.pop("skipped", UNSET)
        skipped: list[AddExpediaListingPhotosResponse201DataSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = AddExpediaListingPhotosResponse201DataSkippedItem.from_dict(skipped_item_data)



                skipped.append(skipped_item)


        _replaced = d.pop("replaced", UNSET)
        replaced: list[AddExpediaListingPhotosResponse201DataReplacedItem] | Unset = UNSET
        if _replaced is not UNSET:
            replaced = []
            for replaced_item_data in _replaced:
                replaced_item = AddExpediaListingPhotosResponse201DataReplacedItem.from_dict(replaced_item_data)



                replaced.append(replaced_item)


        _replace_errors = d.pop("replaceErrors", UNSET)
        replace_errors: list[AddExpediaListingPhotosResponse201DataReplaceErrorsItem] | Unset = UNSET
        if _replace_errors is not UNSET:
            replace_errors = []
            for replace_errors_item_data in _replace_errors:
                replace_errors_item = AddExpediaListingPhotosResponse201DataReplaceErrorsItem.from_dict(replace_errors_item_data)



                replace_errors.append(replace_errors_item)


        add_expedia_listing_photos_response_201_data = cls(
            added=added,
            failed=failed,
            skipped=skipped,
            replaced=replaced,
            replace_errors=replace_errors,
        )


        add_expedia_listing_photos_response_201_data.additional_properties = d
        return add_expedia_listing_photos_response_201_data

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
